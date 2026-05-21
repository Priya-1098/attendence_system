const API_URL = https://attendence_system-71jx.onrender.com;

async function addAttendance(){

    const student_name =
    document.getElementById("studentName").value;

    const date =
    document.getElementById("date").value;

    const status =
    document.getElementById("status").value;

    const response = await fetch(
        `${API_URL}/add_attendance`,
        {
            method:"POST",
            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                student_name,
                date,
                status
            })
        }
    );

    const data = await response.json();

    alert(data.message);

    loadAttendance();
}

async function loadAttendance(){

    const response = await fetch(
        `${API_URL}/get_attendance`
    );

    const data = await response.json();

    let table = "";

    data.forEach(item => {

        table += `
            <tr>
                <td>${item.id}</td>
                <td>${item.student_name}</td>
                <td>${item.date}</td>
                <td>${item.status}</td>
            </tr>
        `;
    });

    document.getElementById(
        "attendanceTable"
    ).innerHTML = table;
}

loadAttendance();