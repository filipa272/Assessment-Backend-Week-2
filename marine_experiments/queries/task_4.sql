SELECT species_name, e.experiment_id,
is_predator,
CASE
WHEN is_predator is TRUE 
THEN (e.score * 1.2)
ELSE e.score
END AS score
FROM species AS sp
JOIN subject AS s
ON s.species_id = sp.species_id
JOIN experiment AS e
ON e.subject_id = s.subject_id
ORDER BY score DESC;