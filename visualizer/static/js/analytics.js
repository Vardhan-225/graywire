// Fetch analytics data and render charts
fetch('/api/analytics')
  .then(res => res.json())
  .then(data => {
    // Timeline Chart
    new Chart(document.getElementById('timelineChart'), {
      type: 'line',
      data: { labels: data.timeline.labels, datasets: [{ label: 'Reports', data: data.timeline.counts, borderColor: '#007bff', fill: false }] },
      options: { plugins: { legend: { display: false } } }
    });
    // Tag Heatmap
    new Chart(document.getElementById('tagHeatmap'), {
      type: 'bar',
      data: { labels: data.tags.labels, datasets: [{ label: 'Tag Frequency', data: data.tags.counts, backgroundColor: '#17a2b8' }] },
      options: { plugins: { legend: { display: false } } }
    });
    // Confidence Histogram
    new Chart(document.getElementById('confidenceChart'), {
      type: 'bar',
      data: { labels: data.confidence.labels, datasets: [{ label: 'Confidence', data: data.confidence.counts, backgroundColor: '#ffc107' }] },
      options: { plugins: { legend: { display: false } } }
    });
    // Source Pie
    new Chart(document.getElementById('sourcePie'), {
      type: 'pie',
      data: { labels: data.sources.labels, datasets: [{ data: data.sources.counts, backgroundColor: ['#007bff','#28a745','#dc3545','#6c757d'] }] },
      options: { plugins: { legend: { position: 'bottom' } } }
    });
  });
