// Discovery Horizon. Author: KEYUR SHAILESHKUMAR PATEL (ORCID https://orcid.org/0009-0008-5261-043X)
// SPDX-License-Identifier: MIT
// Print an HTML file to an A4 PDF with page numbers: node print.js in.html out.pdf "footer text"
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [inp, out, foot] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  await p.pdf({ path: out, format: 'A4', printBackground: true, displayHeaderFooter: true,
    margin: { top: '18mm', bottom: '18mm', left: '17mm', right: '17mm' },
    headerTemplate: '<span></span>',
    footerTemplate: `<div style="font-size:7.5px;color:#666;width:100%;padding:0 17mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>${esc(foot)}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>` });
  await b.close();
})();
