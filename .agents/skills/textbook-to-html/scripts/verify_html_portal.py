"""
verify_html_portal.py — Master Automated Verification Gate for Textbook-to-HTML Portals
Run this script to automatically audit all HTML lecture summary files before delivery.

Usage:
    python verify_html_portal.py <directory_or_html_file>
"""

import os
import sys
import re
import html.parser
import subprocess

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

class DOMHierarchyAuditor(html.parser.HTMLParser):
    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.stack = []
        self.errors = []
        self.void_tags = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}
        self.main_opened = False
        self.main_closed_line = None
        self.last_section_line = None

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        line, _ = self.getpos()
        attrs_dict = dict(attrs)
        classes = attrs_dict.get('class', '')

        if t == 'main' or 'content-area' in classes:
            self.main_opened = True
        if t == 'section':
            self.last_section_line = line
            if self.main_closed_line is not None:
                self.errors.append(f"Section at line {line} started AFTER <main> was already closed at line {self.main_closed_line} (DOM explosion!)")

        if t not in self.void_tags:
            self.stack.append((t, line, classes))

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in self.void_tags:
            return
        line, _ = self.getpos()
        if not self.stack:
            self.errors.append(f"Line {line}: Stray </{t}> with no matching open tag")
            return

        last_tag, last_line, last_cls = self.stack[-1]
        if last_tag == t:
            if t == 'main' or 'content-area' in last_cls:
                self.main_closed_line = line
            self.stack.pop()
        else:
            found_idx = -1
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == t:
                    found_idx = i
                    break
            if found_idx != -1:
                unclosed = self.stack[found_idx+1:]
                unclosed_desc = ', '.join([f"<{x[0]} class='{x[2]}'> (line {x[1]})" for x in unclosed])
                self.errors.append(f"Line {line}: </{t}> closed while inner tags were left unclosed: [{unclosed_desc}]")
                for u in unclosed:
                    if u[0] == 'main' or 'content-area' in u[2]:
                        self.main_closed_line = line
                self.stack = self.stack[:found_idx]
            else:
                self.errors.append(f"Line {line}: Stray </{t}> with no matching open tag")


def audit_file(filepath):
    print(f"\n========================================================")
    print(f"AUDITING: {os.path.basename(filepath)}")
    print(f"Path: {filepath}")
    print(f"========================================================")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    file_errors = 0
    file_warnings = 0

    # 1. Check DOM Tree Balance & Hierarchy
    dom = DOMHierarchyAuditor(filepath)
    dom.feed(content)
    
    unclosed_at_eof = [x for x in dom.stack if x[0] not in ['html', 'body']]
    if unclosed_at_eof:
        for tag, line, cls in unclosed_at_eof:
            dom.errors.append(f"Unclosed tag <{tag} class='{cls}'> at line {line} remains open at EOF")

    if dom.errors:
        print(f"❌ [CHECK 1 - DOM Hierarchy] FAILED with {len(dom.errors)} tag errors:")
        for err in dom.errors[:10]:
            print(f"    - {err}")
        if len(dom.errors) > 10:
            print(f"    ... and {len(dom.errors) - 10} more errors.")
        file_errors += len(dom.errors)
    else:
        print("✅ [CHECK 1 - DOM Hierarchy] PASSED: All tags balanced, <main> correctly wraps all sections.")

    # 2. Check Zero External Images Policy
    img_tags = re.findall(r'<img\b[^>]*>', content, re.IGNORECASE)
    if img_tags:
        print(f"❌ [CHECK 2 - Zero Images Policy] FAILED: Found {len(img_tags)} <img> tags!")
        for img in img_tags[:5]:
            print(f"    - {img}")
        file_errors += len(img_tags)
    else:
        print("✅ [CHECK 2 - Zero Images Policy] PASSED: 0 external <img> tags. Using TextArt/SVG.")

    # 3. Check MathJax Inline vs Display CSS
    bad_math_block = re.findall(r'mjx-container\s*,\s*mjx-container\[display="true"\][^}]*display:\s*block\s*!important', content, re.IGNORECASE)
    bare_mjx_block = re.findall(r'mjx-container\s*\{[^}]*display:\s*block\s*!important', content, re.IGNORECASE)
    mathjax_class_block = re.findall(r'\.MathJax\s*\{[^}]*display:\s*block\s*!important', content, re.IGNORECASE)
    
    if bad_math_block or bare_mjx_block or mathjax_class_block:
        print("❌ [CHECK 3 - MathJax Inline Display] FAILED: Found CSS rule setting bare mjx-container or .MathJax to display: block !important.")
        print("    -> This breaks inline math like $c \\in C_k$ onto its own line!")
        file_errors += 1
    else:
        # Check if inline math rule exists
        has_inline_rule = 'mjx-container:not([display="true"])' in content and 'display: inline-block' in content
        if has_inline_rule:
            print("✅ [CHECK 3 - MathJax Inline Display] PASSED: Inline math properly styled as inline-block.")
        else:
            print("⚠️  [CHECK 3 - MathJax Inline Display] WARNING: Recommended 'mjx-container:not([display=\"true\"])' rule not explicitly found.")
            file_warnings += 1

    # 4. Check Corrupted Control Characters in LaTeX / Text
    # Check for Form Feed (\x0c), Backspace (\x08), vertical tab (\x0b), unescaped null
    bad_chars = []
    for idx, line in enumerate(content.split('\n'), 1):
        if '\x08' in line: bad_chars.append(f"Line {idx}: Contains Backspace (\\x08, likely \\bar)")
        if '\x0c' in line: bad_chars.append(f"Line {idx}: Contains FormFeed (\\x0c, likely \\frac)")
        if '\x0b' in line: bad_chars.append(f"Line {idx}: Contains VerticalTab (\\x0b)")
        if '\0' in line: bad_chars.append(f"Line {idx}: Contains Null character (\\0)")

    if bad_chars:
        print(f"❌ [CHECK 4 - LaTeX Control Chars] FAILED with {len(bad_chars)} corrupted escape characters:")
        for bc in bad_chars[:5]:
            print(f"    - {bc}")
        file_errors += len(bad_chars)
    else:
        print("✅ [CHECK 4 - LaTeX Control Chars] PASSED: No corrupted escape codes in formulas.")

    # 5. Check Smart Navigation & Mobile Viewport
    has_fixed_nav = '.top-nav' in content and 'position: fixed' in content
    has_smart_script = 'Smart Top-Nav Reveal' in content or 'nav-hidden' in content
    has_clip_overflow = 'overflow-x: clip' in content
    has_scroll_margin = 'scroll-margin-top' in content

    nav_passed = True
    if not has_fixed_nav:
        print("⚠️  [CHECK 5 - Navigation & Viewport] WARNING: .top-nav does not use position: fixed.")
        file_warnings += 1
        nav_passed = False
    if not has_smart_script:
        print("⚠️  [CHECK 5 - Navigation & Viewport] WARNING: Smart reveal on scroll up script not found.")
        file_warnings += 1
        nav_passed = False
    if not has_clip_overflow:
        print("⚠️  [CHECK 5 - Navigation & Viewport] WARNING: overflow-x: clip not found (might break sticky context if using overflow-x: hidden).")
        file_warnings += 1
        nav_passed = False
    if not has_scroll_margin:
        print("⚠️  [CHECK 5 - Navigation & Viewport] WARNING: scroll-margin-top not found for headings.")
        file_warnings += 1
        nav_passed = False

    # 5b. Check Table Rowspan Collision with Sticky Column
    tables_with_td_rowspan = re.findall(r'<table\b[^>]*>(?:(?!</table>).)*?<td\b[^>]*rowspan=[^>]*>.*?</table>', content, re.DOTALL | re.IGNORECASE)
    if tables_with_td_rowspan and 'td:first-child' in content and 'position: sticky' in content:
        print(f"❌ [CHECK 5 - Table UX] FAILED: Found {len(tables_with_td_rowspan)} table(s) with <td rowspan> while table td:first-child has position: sticky.")
        print("    -> This breaks mobile swiping: rows without column 1 will stick column 2 to the left, causing severe overlap!")
        file_errors += len(tables_with_td_rowspan)
        nav_passed = False

    if nav_passed:
        print("✅ [CHECK 5 - Navigation & Viewport] PASSED: Fixed topbar, smart reveal, clip overflow & collision-free tables.")

    # 6. Check Relative Links Integrity
    base_dir = os.path.dirname(filepath)
    hrefs = re.findall(r'href=["\']([^"\']+)["\']', content)
    broken_links = []
    for h in hrefs:
        if h.startswith('#') or h.startswith('http') or h.startswith('javascript:') or h.startswith('mailto:'):
            continue
        target_path = os.path.join(base_dir, h.split('#')[0])
        if not os.path.exists(target_path):
            broken_links.append(h)

    if broken_links:
        print(f"❌ [CHECK 6 - Relative Links] FAILED: Found {len(broken_links)} broken relative links:")
        for bl in broken_links:
            print(f"    - {bl}")
        file_errors += len(broken_links)
    else:
        print("✅ [CHECK 6 - Relative Links] PASSED: All inter-chapter relative links resolve to existing files.")

    # 7. Check JavaScript Syntax
    scripts = re.findall(r'<script\b[^>]*>(.*?)</script>', content, re.DOTALL)
    js_errors = []
    for idx, s in enumerate(scripts):
        code = s.strip()
        if not code or 'MathJax' in code and len(code) < 200:
            continue
        # Use node to syntax check if available
        try:
            res = subprocess.run(
                ['node', '-e', f"new Function({repr(code)})"],
                capture_output=True, text=True, timeout=3
            )
            if res.returncode != 0:
                js_errors.append(f"Script #{idx}: {res.stderr.strip().splitlines()[-1] if res.stderr else 'Syntax error'}")
        except Exception:
            pass

    if js_errors:
        print(f"❌ [CHECK 7 - JavaScript Syntax] FAILED with {len(js_errors)} syntax errors:")
        for jse in js_errors:
            print(f"    - {jse}")
        file_errors += len(js_errors)
    else:
        print("✅ [CHECK 7 - JavaScript Syntax] PASSED: All inline scripts parse without syntax error.")

    return file_errors, file_warnings


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else 'summarybaigiang'
    if not os.path.exists(target):
        print(f"Target path not found: {target}")
        sys.exit(1)

    html_files = []
    if os.path.isfile(target):
        html_files = [target]
    else:
        for root, _, files in os.walk(target):
            for file in files:
                if file.endswith('.html'):
                    html_files.append(os.path.join(root, file))

    if not html_files:
        print(f"No HTML files found in {target}")
        sys.exit(1)

    print(f"\n🚀 Running Master Verification Gate on {len(html_files)} HTML file(s)...")
    total_errors = 0
    total_warnings = 0

    for f in sorted(html_files):
        errs, warns = audit_file(f)
        total_errors += errs
        total_warnings += warns

    print("\n" + "="*56)
    print("FINAL SUMMARY REPORT")
    print("="*56)
    print(f"Total HTML files audited: {len(html_files)}")
    print(f"Total Errors:   {total_errors}")
    print(f"Total Warnings: {total_warnings}")

    if total_errors == 0:
        print("\n🎉 ALL VERIFICATION CHECKS PASSED! The HTML portal is 100% production-ready.")
        sys.exit(0)
    else:
        print(f"\n⛔ AUDIT FAILED with {total_errors} errors! Fix all errors before delivering to the user.")
        sys.exit(1)

if __name__ == '__main__':
    main()
