const STORAGE_KEY = "scam_shield_pattern_stats_v1";

export function createEmptyPatternStats() {
  return {
    totalAnalyzed: 0,
    suspiciousCount: 0,
    categoryCounts: {},
    tacticCounts: {}
  };
}

export function loadPatternStats() {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return createEmptyPatternStats();
    const parsed = JSON.parse(raw);
    return {
      totalAnalyzed: Number(parsed.totalAnalyzed) || 0,
      suspiciousCount: Number(parsed.suspiciousCount) || 0,
      categoryCounts:
        parsed.categoryCounts && typeof parsed.categoryCounts === "object"
          ? parsed.categoryCounts
          : {},
      tacticCounts:
        parsed.tacticCounts && typeof parsed.tacticCounts === "object"
          ? parsed.tacticCounts
          : {}
    };
  } catch {
    return createEmptyPatternStats();
  }
}

export function savePatternStats(stats) {
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(stats));
  } catch {
    // Ignore storage quota or private-mode errors safely.
  }
}

export function recordPatternStats(patternReport, riskLevel) {
  const current = loadPatternStats();
  const isSuspicious =
    riskLevel === "HIGH" ||
    riskLevel === "MEDIUM" ||
    Boolean(patternReport?.has_patterns);

  const nextCategoryCounts = { ...current.categoryCounts };
  for (const cat of patternReport?.detected_categories || []) {
    if (cat?.id) {
      nextCategoryCounts[cat.id] = (nextCategoryCounts[cat.id] || 0) + 1;
    }
  }

  const nextTacticCounts = { ...current.tacticCounts };
  for (const tactic of patternReport?.manipulation_tactics || []) {
    if (tactic?.id) {
      nextTacticCounts[tactic.id] = (nextTacticCounts[tactic.id] || 0) + 1;
    }
  }

  const nextStats = {
    totalAnalyzed: current.totalAnalyzed + 1,
    suspiciousCount: current.suspiciousCount + (isSuspicious ? 1 : 0),
    categoryCounts: nextCategoryCounts,
    tacticCounts: nextTacticCounts
  };

  savePatternStats(nextStats);
  return nextStats;
}

export function clearPatternStats() {
  const empty = createEmptyPatternStats();
  try {
    window.localStorage.removeItem(STORAGE_KEY);
  } catch {
    // Ignore storage errors safely.
  }
  return empty;
}

export function getTopCounts(countsMap, limit = 5) {
  return Object.entries(countsMap || {})
    .filter(([, count]) => count > 0)
    .sort((a, b) => b[1] - a[1])
    .slice(0, limit);
}
