-- Chạy SAU pha2_b16_curate (dựng lại DB từ B5 thì chạy lại)
UPDATE state_changes SET reliable=0 WHERE entity_id='c00001' AND attribute='cultivation' AND realm_id IN ('linh_tuong','linh_suat') AND reliable=1;
UPDATE state_changes SET new_value='Hàn Lập', old_value='Huyền Cốt thượng nhân', value_id='c00001' WHERE entity_id='i00025' AND attribute='owner' AND seq=439;
DELETE FROM state_changes WHERE entity_id='c00001' AND attribute='owner' AND seq IN (422,440);
UPDATE state_changes SET attribute='other' WHERE entity_id='i00129' AND attribute='owner' AND new_value='Giác Xi Tộc';
DELETE FROM state_changes WHERE entity_id='x00088' AND attribute='owner' AND new_value='ngoại lai nhân (suy đoán)';
DELETE FROM state_changes WHERE entity_id='c00101' AND seq=1958 AND new_value='trọng thương mất tin';
UPDATE life_events SET subj_id=(SELECT id FROM characters WHERE name='Thạch Tiêm Vân') WHERE subj_id='c00594' AND at_seq IN (2385,2386);
UPDATE characters SET gender='nam' WHERE id='c00633';
UPDATE web_char SET gender='nam' WHERE id='c00633';
UPDATE appearances SET ref_id='c00280' WHERE ref_id='x00042';
UPDATE appearance_parts SET ref_id='c00280' WHERE ref_id='x00042';
