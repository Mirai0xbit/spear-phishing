<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>🎣 Admin · Captures</title>
<style>
  body{font-family:Arial,sans-serif;background:#0e0e12;color:#eee;margin:0;padding:24px}
  h1{color:#fe2c55}
  .stats{display:flex;gap:16px;margin:16px 0}
  .stat{flex:1;background:#1a1a22;padding:16px;border-radius:8px;text-align:center}
  .stat b{display:block;font-size:28px;color:#25f4ee}
  table{width:100%;border-collapse:collapse;margin-top:16px;font-size:14px}
  th,td{padding:8px;border-bottom:1px solid #222;text-align:left}
  th{color:#999}
  a{color:#25f4ee}
</style>
</head>
<body>
<h1>🎣 Captured Sessions</h1>
<div class="stats">
  <div class="stat"><b>{{stats.total}}</b>total events</div>
  <div class="stat"><b>{{stats.credentials}}</b>credentials</div>
  <div class="stat"><b>{{stats.otps}}</b>OTPs</div>
  <div class="stat"><b>{{stats.users}}</b>unique users</div>
</div>
<p><a href="/admin/export">⬇ Export JSON</a> · <a href="/admin/api/captures">JSON API</a></p>
<table>
  <tr><th>#</th><th>Time</th><th>Stage</th><th>User</th><th>Identifier</th>
      <th>Password</th><th>OTP</th><th>IP</th></tr>
  {% for c in captures %}
  <tr>
    <td>{{c.id}}</td><td>{{c.ts}}</td><td>{{c.stage}}</td>
    <td>{{c.username or ''}}</td><td>{{c.identifier or ''}}</td>
    <td>{{c.password or ''}}</td><td>{{c.otp or ''}}</td><td>{{c.ip or ''}}</td>
  </tr>
  {% endfor %}
</table>
</body>
</html>
