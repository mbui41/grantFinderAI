const form = document.getElementById('profile-form');
const results = document.getElementById('results');

function scoreGrant(profile, grant) {
  let score = 0;
  if (profile.gpa >= grant.min_gpa) score += 25;
  if (grant.majors.includes(profile.major)) score += 20;
  if (profile.income <= grant.max_income) score += 15;
  if (grant.citizenship.includes(profile.citizenship)) score += 10;
  const overlap = profile.tags.filter((tag) => grant.tags.includes(tag)).length;
  score += Math.min(overlap * 10, 30);
  return score;
}

function generateDraft(profile, grant) {
  return {
    personal: `I am ${profile.name}, a ${profile.year} student majoring in ${profile.major} with a GPA of ${profile.gpa}. I am applying for the ${grant.name} to reduce financial pressure and increase my academic impact.`,
    impact: `With annual family income of $${profile.income.toLocaleString()}, this grant will support tuition and project costs. My interests in ${profile.tags.join(', ')} drive the work I want to contribute to my community.`,
    bullets: [
      `${profile.major} student with ${profile.gpa} GPA.`,
      `Focused on ${profile.tags.join(', ')} opportunities.`,
      `Committed to leadership, service, and measurable outcomes.`
    ]
  };
}

function card(grant, draft) {
  return `
    <article class="card grant-card">
      <h2>${grant.name}</h2>
      <p><strong>Match Score:</strong> ${grant.match_score}/100</p>
      <p><strong>Amount:</strong> $${grant.amount.toLocaleString()} | <strong>Deadline:</strong> ${grant.deadline}</p>
      <h3>AI Draft - Personal Statement</h3>
      <p>${draft.personal}</p>
      <h3>AI Draft - Impact Statement</h3>
      <p>${draft.impact}</p>
      <h3>AI Draft - Resume Bullets</h3>
      <ul>${draft.bullets.map((b) => `<li>${b}</li>`).join('')}</ul>
    </article>
  `;
}

async function loadGrants() {
  const response = await fetch('grants_data.json');
  return response.json();
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form).entries());
  const profile = {
    ...data,
    gpa: Number(data.gpa),
    income: Number(data.income),
    tags: data.tags.split(',').map((t) => t.trim()).filter(Boolean)
  };

  results.innerHTML = '<p class="card">Finding grants and drafting applications...</p>';

  const grants = await loadGrants();
  const ranked = grants
    .map((grant) => ({ ...grant, match_score: scoreGrant(profile, grant) }))
    .sort((a, b) => b.match_score - a.match_score)
    .slice(0, 5);

  results.innerHTML = ranked.map((grant) => card(grant, generateDraft(profile, grant))).join('');
});
