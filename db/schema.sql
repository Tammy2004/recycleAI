CREATE TABLE images (
    image_id SERIAL PRIMARY KEY,
    image_path TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE image_params (
    param_id SERIAL PRIMARY KEY,
    image_id INT REFERENCES images(image_id) ON DELETE CASCADE,
    cnn_label TEXT,
    confidence FLOAT,
    latency_ms INT
);

CREATE TABLE quantum_image_params (
    quantum_param_id SERIAL PRIMARY KEY,
    image_id INT REFERENCES images(image_id) ON DELETE CASCADE,
    q_label TEXT,
    q_confidence FLOAT,
    latency_ms INT
);

-- Seed data for images table
INSERT INTO images (image_path) VALUES
    ('/uploads/plastic_bottle_001.jpg'),
    ('/uploads/aluminum_can_002.jpg'),
    ('/uploads/glass_jar_003.jpg'),
    ('/uploads/cardboard_box_004.jpg'),
    ('/uploads/mixed_waste_005.jpg'),
    ('/uploads/paper_sheet_006.jpg'),
    ('/uploads/metal_scrap_007.jpg'),
    ('/uploads/organic_waste_008.jpg');

-- Seed data for image_params (CNN analysis results)
INSERT INTO image_params (image_id, cnn_label, confidence, latency_ms) VALUES
    (1, 'plastic', 0.95, 120),
    (2, 'metal', 0.88, 98),
    (3, 'glass', 0.92, 105),
    (4, 'paper', 0.87, 89),
    (5, 'non_recyclable', 0.73, 145),
    (6, 'paper', 0.91, 78),
    (7, 'metal', 0.84, 112),
    (8, 'organic', 0.79, 134);

-- Seed data for quantum_image_params (Quantum analysis results)
INSERT INTO quantum_image_params (image_id, q_label, q_confidence, latency_ms) VALUES
    (1, 'recyclable_plastic', 0.93, 2800),
    (2, 'recyclable_aluminum', 0.91, 3200),
    (3, 'recyclable_glass', 0.89, 2950),
    (4, 'recyclable_cardboard', 0.85, 3100),
    (5, 'mixed_contaminated', 0.71, 3850),
    (6, 'recyclable_paper', 0.88, 2750),
    (7, 'recyclable_steel', 0.82, 3400),
    (8, 'compostable_organic', 0.76, 3650);
