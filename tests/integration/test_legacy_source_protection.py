import pytest
from guided_notes.db import connection,write_transaction
from guided_notes.notes.writeback import _claim_lease
from guided_notes.http import ApiError
from legacy_retirement_support import seed_legacy,seed_legacy_notes,old_notes_contents


@pytest.mark.parametrize('expires,blocks',[(1,0),(9999999999,0),(1,1)])
def test_legacy_lease_is_never_replaced_even_after_expiry(classroom_app,expires,blocks):
    with classroom_app.app_context():
        db=connection();seed_legacy(db);seed_legacy_notes(db,expires=expires,blocks=blocks)
        before=old_notes_contents(db)
        with pytest.raises(ApiError) as caught:
            with write_transaction() as tx:
                _claim_lease(tx,{'spreadsheet_id':'legacy-sheet','sheet_id':7},'new-operation')
        assert caught.value.code=='SOURCE_BUSY'
        assert old_notes_contents(db)==before
