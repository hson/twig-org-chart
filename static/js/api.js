export async function fetchEmployees() {
  const response = await fetch('/employees');
  if (!response.ok) {
    throw new Error('Failed to fetch employees');
  }
  return response.json();
}

export async function updateEmployees(chartData) {
  const response = await fetch('/update_employees', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(chartData),
  });

  if (!response.ok) {
    throw new Error('Failed to update data on server');
  }

  return response.json();
}
