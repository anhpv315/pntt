-- Chạy SAU pha2_b16_curate (dựng lại DB từ B5 thì chạy lại)
UPDATE state_changes SET reliable=0 WHERE entity_id='c00001' AND attribute='cultivation' AND realm_id IN ('linh_tuong','linh_suat') AND reliable=1;
UPDATE state_changes SET new_value='Hàn Lập', old_value='Huyền Cốt thượng nhân', value_id='c00001' WHERE entity_id='i00025' AND attribute='owner' AND seq=439;
DELETE FROM state_changes WHERE entity_id='c00001' AND attribute='owner' AND seq IN (422,440);
UPDATE state_changes SET attribute='other' WHERE entity_id='i00129' AND attribute='owner' AND new_value='Giác Xi Tộc';
DELETE FROM state_changes WHERE entity_id='x00088' AND attribute='owner' AND new_value='ngoại lai nhân (suy đoán)';
