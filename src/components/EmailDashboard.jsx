import { useEffect, useState } from "react";
import Papa from "papaparse";

export default function EmailDashboard() {
  const [emails, setEmails] = useState([]);
  const [stats, setStats] = useState({ total: 0, pending: 0, sent: 0, urgent: 0 });

  // Load CSV on mount
  useEffect(() => {
    fetch("/sample_emails.csv")
      .then((res) => res.text())
      .then((csvText) => {
        Papa.parse(csvText, {
          header: true,
          skipEmptyLines: true,
          complete: (results) => {
            const data = results.data.map((email, idx) => ({
              id: idx + 1,
              sender: email.sender,
              subject: email.subject,
              body: email.body,
              sent_date: email.sent_date,
              status: "Pending",
              urgent: /urgent|critical/i.test(email.subject),
            }));
            setEmails(data);
            updateStats(data);
          },
        });
      });
  }, []);

  const updateStats = (emails) => {
    const total = emails.length;
    const pending = emails.filter((e) => e.status === "Pending").length;
    const sent = emails.filter((e) => e.status === "Sent").length;
    const urgent = emails.filter((e) => e.urgent).length;
    setStats({ total, pending, sent, urgent });
  };

  const sendEmail = (id) => {
    const updated = emails.map((e) =>
      e.id === id ? { ...e, status: "Sent" } : e
    );
    setEmails(updated);
    updateStats(updated);
  };

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">Email Dashboard</h1>
      <p className="mb-4">
        Total: {stats.total} | Pending: {stats.pending} | Sent: {stats.sent} | Urgent: {stats.urgent}
      </p>

      <table className="w-full border">
        <thead className="bg-gray-100">
          <tr>
            <th className="p-2 border">Sender</th>
            <th className="p-2 border">Subject</th>
            <th className="p-2 border">Body</th>
            <th className="p-2 border">Sent Date</th>
            <th className="p-2 border">Status</th>
            <th className="p-2 border">Action</th>
          </tr>
        </thead>
        <tbody>
          {emails.map((email) => (
            <tr
              key={email.id}
              className={`hover:bg-gray-50 ${email.urgent ? "bg-red-100" : ""}`}
            >
              <td className="p-2 border">{email.sender}</td>
              <td className="p-2 border">{email.subject}</td>
              <td className="p-2 border">{email.body}</td>
              <td className="p-2 border">{email.sent_date}</td>
              <td
                className={`p-2 border font-semibold ${
                  email.status === "Pending" ? "text-yellow-600" : "text-green-600"
                }`}
              >
                {email.status}
              </td>
              <td className="p-2 border">
                {email.status === "Pending" && (
                  <button
                    onClick={() => sendEmail(email.id)}
                    className="px-3 py-1 bg-blue-500 text-white rounded hover:bg-blue-600"
                  >
                    Send
                  </button>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
