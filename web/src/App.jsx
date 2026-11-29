import { useEffect, useState } from "react";
import DoctorPanel from "./DoctorPanel";
import AppointmentPanel from "./AppointmentPanel";
import CallScreen from "./CallScreen";
import { getDoctors, getAppointments } from "./api";
import "./App.css";

export default function App() {
  const [doctors, setDoctors] = useState([]);
  const [appointments, setAppointments] = useState([]);
  const [callOpen, setCallOpen] = useState(false);

  // Retry every 4 seconds; log any failure so it's visible in the console
  useEffect(() => {
    const load = () =>
      getDoctors()
        .then(setDoctors)
        .catch((e) => console.error("doctors failed:", e));
    load();
    const id = setInterval(load, 4000);
    return () => clearInterval(id);
  }, []);

  useEffect(() => {
    const load = () =>
      getAppointments()
        .then(setAppointments)
        .catch((e) => console.error("appointments failed:", e));
    load();
    const id = setInterval(load, 4000);
    return () => clearInterval(id);
  }, []);

  return (
    <div className="app-shell">
      <div className="tricolour" />
      <header>
        <div className="brand">
          <span className="brand-name">CareDesk</span>
          <span className="brand-sub">Clinic Booking · District Hospitals</span>
        </div>
        <div className="header-right">
          <span className="status">
            <span className="dot" /> Live
          </span>
          <button className="try-call" onClick={() => setCallOpen(true)}>
            Try Call
          </button>
        </div>
      </header>

      <div className="interop">
        <span className="interop-badge">Easily interoperable with the existing apps</span>
        <span className="interop-text">
          Supports existing government health platforms. It does not replace them.
        </span>
      </div>

      <div className="app">
        <main>
          <DoctorPanel doctors={doctors} />
          <AppointmentPanel appointments={appointments} />
        </main>
      </div>

      {callOpen && (
        <CallScreen
          onClose={() => {
            setCallOpen(false);
            getAppointments().then(setAppointments).catch(console.error);
          }}
        />
      )}
    </div>
  );
}