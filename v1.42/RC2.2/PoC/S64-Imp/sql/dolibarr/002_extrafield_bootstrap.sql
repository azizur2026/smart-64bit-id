-- PoC bootstrap: Dolibarr contact extrafield "s64_id" (NOT created via UI)
-- Assumptions: table prefix llx_, entity 1, elementtype socpeople,
--              dolibarr/dolibarr:latest, MariaDB 11.4
-- Not idempotent: re-running fails on duplicate key / existing column.
INSERT INTO llx_extrafields
 (name,entity,elementtype,label,type,size,fieldunique,fieldrequired,perms,enabled,pos,
  alwayseditable,list,printable,showintooltip,totalizable,personal_data,fk_user_author,datec)
VALUES
 ('s64_id',1,'socpeople','S64 ID','varchar','32',0,0,NULL,NULL,1,0,1,0,0,0,0,1,NOW());

ALTER TABLE llx_socpeople_extrafields ADD COLUMN s64_id varchar(32) NULL;
