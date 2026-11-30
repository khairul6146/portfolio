#!/usr/bin/env python3
p='index.html'
s=open(p).read()
n0=len(s)

# --- 1) Timeline fix
s = s.replace(
'''      <div class="tl-item">
        <div class="role">Senior Technician \u2192 Technician \u2014 Autoliv Hirotako Sdn. Bhd.</div>
        <div class="meta">Mar 2016 \u2013 Dec 2022 \u00b7 Seri Kembangan, Selangor</div>
        <ul>
          <li>Owned steering wheel testing with extended responsibility for airbag, seatbelt testing &amp; calibration activities; ensured lab testing accuracy &amp; compliance; mentored junior technicians.</li>
        </ul>
      </div>''',
'''      <div class="tl-item">
        <div class="role">Senior Technician \u2014 Autoliv Hirotako Sdn. Bhd.</div>
        <div class="meta">Jan 2018 \u2013 Dec 2022 \u00b7 promoted from Technician \u00b7 Seri Kembangan, Selangor</div>
        <ul>
          <li>Owned steering wheel testing with extended responsibility for airbag, seatbelt testing &amp; calibration activities; ensured lab testing accuracy &amp; compliance; mentored junior technicians.</li>
        </ul>
      </div>
      <div class="tl-item">
        <div class="role">Technician \u2014 Autoliv Hirotako Sdn. Bhd.</div>
        <div class="meta">Mar 2016 \u2013 Dec 2017 \u00b7 Seri Kembangan, Selangor</div>
        <ul>
          <li>Performed airbag testing and calibration planning; maintained lab equipment and monitored testing compliance.</li>
        </ul>
      </div>''')

# --- 7) stat card
s = s.replace(
'''      <div class="b b-wide">
        <div class="num">17025</div>
        <div class="lbl">ISO/IEC certified Internal Quality Auditor \u00b7 IATF 16949 auditee experience</div>
      </div>''',
'''      <div class="b b-wide">
        <div class="num">ISO\u2726</div>
        <div class="lbl"><b>17025</b> certified Internal Quality Auditor \u00b7 IATF 16949 auditee \u00b7 zero major findings across the scope</div>
      </div>''')

# --- 2) showcase images
s = s.replace('''<div class="ph">Dashboard screenshot<br>coming soon</div>
        <div class="card-body">
          <h3>Calibration Compliance''',
'''<div class="shot"><img src="dash-calibration.png" alt="Calibration compliance dashboard mockup"></div>
        <div class="card-body">
          <h3>Calibration Compliance''')
s = s.replace('''<div class="ph">Dashboard screenshot<br>coming soon</div>
        <div class="card-body">
          <h3>Audit &amp; NCAR Monitoring</h3>''',
'''<div class="shot"><img src="dash-audit.png" alt="Audit and NCAR monitoring dashboard mockup"></div>
        <div class="card-body">
          <h3>Audit &amp; NCAR Monitoring</h3>''')
s = s.replace('''<div class="ph">Dashboard screenshot<br>coming soon</div>
        <div class="card-body">
          <h3>Quality KPI''',
'''<div class="shot"><img src="dash-kpi.png" alt="Quality KPI dashboard mockup"></div>
        <div class="card-body">
          <h3>Quality KPI''')
s = s.replace('''<div class="ph">Dashboard screenshot<br>coming soon</div>
        <div class="card-body">
          <h3>NC Report Automation Workflow</h3>''',
'''<div class="shot"><img src="dash-ncflow.png" alt="NC report automation workflow mockup"></div>
        <div class="card-body">
          <h3>NC Report Automation Workflow</h3>''')

s = s.replace(
'''.ph{background:repeating-linear-gradient(45deg,#262B34,#262B34 12px,#2E3440 12px,#2E3440 24px);height:160px;display:flex;align-items:center;justify-content:center;color:var(--text-on-dark);opacity:.9;font-size:.85rem;text-align:center;padding:0 16px;border-bottom:1px solid #3A4250}''',
'''.shot{border-bottom:1px solid #3A4250;aspect-ratio:12/7;overflow:hidden;background:#10141C}
  .shot img{width:100%;height:100%;object-fit:cover;display:block}''')

s = s.replace('<p class="foot-note">All figures, asset IDs, and organizational names shown are anonymized dummy data for portfolio demonstration.</p>',
              '<p class="foot-note">Dashboard visuals are stylized mockups built from anonymized figures for portfolio demonstration \u2014 live Power BI walkthroughs available on request.</p>')

# --- 4) About rewrite
s = s.replace(
'''    <p>I'm a senior specialist in automotive testing, calibration and metrology with <b>10+ years at Autoliv Hirotako</b>, the global tier-1 leader in automotive safety systems. I manage calibration and traceability for <b>700+ measurement and test equipment assets</b> under ISO/IEC 17025:2017 \u2014 sustained with <b>zero major audit findings</b> \u2014 and have hands-on IATF 16949 experience as an auditee in an automotive test environment.</p>
    <p>My edge is the intersection of two skill sets that rarely meet: deep audit, calibration &amp; PV testing expertise, and practical Power BI / Power Apps / Power Automate development. I build the dashboards and automated controls that keep a lab permanently audit-ready.</p>''',
'''    <p>I started on the test bench \u2014 airbag rigs and calibration plans as a technician \u2014 and grew into owning the <b>calibration &amp; traceability program for 700+ assets</b> at Autoliv Hirotako, the global tier-1 leader in automotive safety systems. A decade in the same lab taught me exactly where compliance breaks: not in the standards, but in the manual paperwork around them.</p>
    <p>So I taught myself to build. Power BI, Power Apps, Power Automate, Office Scripts, VBA \u2014 every solution maps back to a real lab pain point: due-date chasing, audit evidence hunting, version-mismatch reports. The result is a lab that stays <b>permanently audit-ready</b> \u2014 zero major findings under ISO/IEC 17025:2017, with IATF 16949 auditee experience in an automotive test environment.</p>''')

# --- 6) skills grouping
s = s.replace(
'''    <div class="skills">
      <span class="skill"><b>ISO 17025</b> auditing</span>
      <span class="skill"><b>IATF 16949</b></span>
      <span class="skill"><b>Power BI</b></span>
      <span class="skill"><b>Power Apps</b></span>
      <span class="skill"><b>Power Automate</b></span>
      <span class="skill"><b>DAX</b></span>
      <span class="skill"><b>Excel VBA</b></span>
      <span class="skill"><b>Office Scripts</b></span>
      <span class="skill"><b>SharePoint</b></span>
      <span class="skill"><b>Calibration management</b></span>
      <span class="skill"><b>Measurement uncertainty</b> analysis</span>
      <span class="skill"><b>Product Validation</b> (PV) &amp; system testing</span>
      <span class="skill"><b>DAQ &amp; sensor integration</b></span>
      <span class="skill"><b>Kaizen</b> &amp; continuous improvement</span>
    </div>''',
'''    <div class="skill-groups">
      <div class="sgroup">
        <div class="sgroup-h">Compliance &amp; Auditing</div>
        <div class="skills">
          <span class="skill"><b>ISO 17025</b> auditing</span>
          <span class="skill"><b>IATF 16949</b> auditee</span>
          <span class="skill"><b>Calibration management</b></span>
          <span class="skill"><b>Measurement uncertainty</b> analysis</span>
          <span class="skill"><b>Kaizen</b> &amp; continuous improvement</span>
        </div>
      </div>
      <div class="sgroup">
        <div class="sgroup-h">Testing &amp; Metrology</div>
        <div class="skills">
          <span class="skill"><b>Product Validation</b> (PV) &amp; system testing</span>
          <span class="skill"><b>DAQ &amp; sensor integration</b></span>
          <span class="skill"><b>High-speed camera</b> test setups</span>
          <span class="skill"><b>Airbag / seatbelt / steering wheel</b> systems</span>
        </div>
      </div>
      <div class="sgroup">
        <div class="sgroup-h">Automation &amp; Data</div>
        <div class="skills">
          <span class="skill"><b>Power BI</b></span>
          <span class="skill"><b>Power Apps</b></span>
          <span class="skill"><b>Power Automate</b></span>
          <span class="skill"><b>DAX</b> / <b>Power Query</b></span>
          <span class="skill"><b>Excel VBA</b> / <b>Office Scripts</b></span>
          <span class="skill"><b>SharePoint</b></span>
        </div>
      </div>
    </div>''')

# add css for groups + edu
s = s.replace('''  /* SHOWCASE */''',
'''  /* SKILL GROUPS */
  .skill-groups{display:flex;flex-direction:column;gap:22px}
  .sgroup-h{font-size:.8rem;color:var(--accent-text);text-transform:uppercase;letter-spacing:1.4px;margin-bottom:10px;font-weight:700}

  /* EDUCATION */
  .edu{display:flex;flex-wrap:wrap;gap:12px}
  .edu-item{background:var(--surface);backdrop-filter:blur(8px);border:1px solid rgba(30,34,42,.55);border-radius:10px;padding:14px 18px;min-width:250px;flex:1}
  .edu-item b{display:block;color:var(--text-on-dark);font-size:.95rem}
  .edu-item span{font-size:.8rem;color:var(--text-on-dark);opacity:.85}

  /* SHOWCASE */''', 1)

# insert education section before certs
s = s.replace('''<!-- 6. CERTIFICATIONS -->''',
'''<!-- 5b. EDUCATION & LANGUAGES -->
<section id="education">
  <div class="wrap reveal">
    <h2>Education &amp; Languages</h2>
    <div class="edu">
      <div class="edu-item"><b>Diploma, Aircraft Maintenance Engineering</b><span>Nilai University \u00b7 2013 \u2013 2015</span></div>
      <div class="edu-item"><b>Higher National Diploma, Mechanical Engineering</b><span>Pertama Institute of Technology \u00b7 2009 \u2013 2012</span></div>
      <div class="edu-item"><b>Languages</b><span>Bahasa Malaysia (native) \u00b7 English (professional working proficiency)</span></div>
    </div>
  </div>
</section>

<!-- 6. CERTIFICATIONS -->''')

# nav link
s = s.replace('<li><a href="#experience">Experience</a></li>',
              '<li><a href="#experience">Experience</a></li>\n      <li><a href="#education">Education</a></li>')

# --- 3) og tags + favicon
s = s.replace('''<title>Mohamad Khairul Akmal \u2014 Test, Calibration & Metrology | Power BI Automation</title>''',
'''<title>Mohamad Khairul Akmal \u2014 Test, Calibration &amp; Metrology | Power BI Automation</title>
<meta name="description" content="Senior specialist in automotive testing, calibration &amp; metrology \u2014 700+ assets under ISO/IEC 17025:2017 with zero major audit findings, plus lab-wide Power BI &amp; Power Automate automation. Open to senior roles in Klang Valley.">
<meta property="og:type" content="website">
<meta property="og:title" content="Mohamad Khairul Akmal \u2014 Test, Calibration &amp; Metrology">
<meta property="og:description" content="10+ years at a global tier-1 automotive safety supplier. 700+ calibration assets, zero major audit findings, lab-wide Power BI automation.">
<meta property="og:image" content="https://khairul6146.github.io/portfolio/profile.jpg">
<meta property="og:url" content="https://khairul6146.github.io/portfolio/">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">''')

open(p,'w').write(s)
print('patched, size', n0, '->', len(s))
