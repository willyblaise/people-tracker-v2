import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8001";

function App() {
  const [people, setPeople] = useState([]);

  const [form, setForm] = useState({
    first_name: "",
    last_name: "",
    email: "",
    phone_number: "",
    age: "",
    occupation: ""
  });

  const fetchPeople = async () => {
    const res = await fetch(`${API}/people`);
    const data = await res.json();
    setPeople(data);
  };

  useEffect(() => {
    fetchPeople();
  }, []);

  const addPerson = async (e) => {
    e.preventDefault();

    await fetch(`${API}/people`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ...form,
        age: form.age ? Number(form.age) : null
      })
    });

    setForm({
      first_name: "",
      last_name: "",
      email: "",
      phone_number: "",
      age: "",
      occupation: ""
    });

    fetchPeople();
  };

  const deletePerson = async (id) => {
    await fetch(`${API}/people/${id}`, {
      method: "DELETE"
    });

    fetchPeople();
  };

  return (
    <div style={{ padding: 30, fontFamily: "Arial" }}>
    <h1>People Tracker v2</h1>

    <form onSubmit={addPerson} style={{ display: "grid", gap: 10, maxWidth: 400 }}>
    <input placeholder="First Name"
    value={form.first_name}
    onChange={(e) => setForm({ ...form, first_name: e.target.value })}
    />

    <input placeholder="Last Name"
    value={form.last_name}
    onChange={(e) => setForm({ ...form, last_name: e.target.value })}
    />

    <input placeholder="Email"
    value={form.email}
    onChange={(e) => setForm({ ...form, email: e.target.value })}
    />

    <input placeholder="Phone Number"
    value={form.phone_number}
    onChange={(e) => setForm({ ...form, phone_number: e.target.value })}
    />

    <input placeholder="Age"
    value={form.age}
    onChange={(e) => setForm({ ...form, age: e.target.value })}
    />

    <input placeholder="Occupation"
    value={form.occupation}
    onChange={(e) => setForm({ ...form, occupation: e.target.value })}
    />

    <button type="submit">Add Person</button>
    </form>

    <hr />

    <ul style={{ listStyle: "none", padding: 0 }}>
    {people.map((p) => (
      <li key={p.id} style={{ marginBottom: 10 }}>
      <strong>{p.first_name} {p.last_name}</strong>
      <div>{p.email} | {p.phone_number}</div>
      <div>{p.age} | {p.occupation}</div>

      <button onClick={() => deletePerson(p.id)}>
      Delete
      </button>
      </li>
    ))}
    </ul>
    </div>
  );
}

export default App;
