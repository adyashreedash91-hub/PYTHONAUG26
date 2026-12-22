
import { useState, useEffect } from "react";
import axios from "axios";

function App() {
  const [employees, setEmployees] = useState([]);

  const API_URL = "http://127.0.0.1:8000/api/employee/";

  const getEmployees = async () => {
    try {
      const response = await axios.get(API_URL + "list/");
      setEmployees(response.data);
    } catch (error) {
      console.log("Error fetching employees:", error);
    }
  };

  useEffect(() => {
    getEmployees();
  }, []);

  return (
    <div className="min-h-screen bg-purple-600 p-8">

      <div className="bg-white rounded-lg p-5 mt-8 w-full">
        <h2 className="text-xl font-bold mb-4 text-center">
          Employee List
        </h2>

        <div className="overflow-x-auto">
          <table className="w-full border-collapse border">
            <thead>
              <tr className="bg-purple-200">
                <th className="border p-2">Name</th>
                <th className="border p-2">Age</th>
                <th className="border p-2">City</th>
                <th className="border p-2">Salary</th>
                <th className="border p-2">Gender</th>
              </tr>
            </thead>

            <tbody>
              {employees.map((emp) => (
                <tr key={emp.id}>
                  <td className="border p-2">{emp.name}</td>
                  <td className="border p-2">{emp.age}</td>
                  <td className="border p-2">{emp.city}</td>
                  <td className="border p-2">{emp.salary}</td>
                  <td className="border p-2">{emp.gender}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

    </div>
  );
}

export default App;

