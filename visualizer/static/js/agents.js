// Agent Sidebar Panel
fetch('/api/agents')
  .then(res => res.json())
  .then(agents => {
    const sidebar = document.getElementById("agent-sidebar");
    agents.forEach(agent => {
      const statusClass = agent.status === 'running' ? 'success' : agent.status === 'error' ? 'danger' : 'secondary';
      const card = `
        <a href="#" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center border-${statusClass}">
          <span><strong>${agent.name}</strong></span>
          <span class="badge bg-${statusClass}">${agent.status}</span>
          <span class="ms-2 text-muted" title="Last run">${new Date(agent.last_run).toLocaleString()}</span>
        </a>`;
      sidebar.innerHTML += card;
    });
  });
