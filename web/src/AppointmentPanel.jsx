const COVERAGE_LABELS = {
  covered: "Covered",
  "partly covered": "Partly covered",
  "not covered": "Not covered",
  pending: "Pending",
};

function CoverageBadge({ status }) {
  const key = status || "pending";
  return <span className={`coverage coverage-${key.replace(" ", "-")}`}>{COVERAGE_LABELS[key] ?? key}</span>;
}

export default function AppointmentPanel({ appointments }) {
  return (
    <section>
      <h2>Appointments</h2>
      {appointments.length === 0 ? (
        <p className="muted">No appointments booked.</p>
      ) : (
        <>
          <table>
            <thead>
              <tr>
                <th>Doctor</th>
                <th>Department</th>
                <th>Date</th>
                <th>Time</th>
                <th>Phone</th>
                <th>Coverage</th>
              </tr>
            </thead>
            <tbody>
              {appointments.map((a) => (
                <tr key={a.id}>
                  <td>{a.doctor_name}</td>
                  <td>{a.department || "—"}</td>
                  <td>{a.date}</td>
                  <td>{a.time}</td>
                  <td>{a.patient_phone}</td>
                  <td>
                    <CoverageBadge status={a.coverage_status} />
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="muted note">
            Coverage is indicative. Hospital staff confirm every answer.
          </p>
        </>
      )}
    </section>
  );
}