from db.models.test import Test

class TestCRUD:
    def __init__(self, db_session):
        self.db = db_session

    def create_test(self, name, method_name, project_id, session_id, env, browser, author_id, status_id, start_time=None, end_time=None):
        new_test = Test(
            name=name,
            method_name=method_name,
            project_id=project_id,
            session_id=session_id,
            env=env,
            browser=browser,
            author_id=author_id,
            status_id=status_id,
            start_time=start_time,
            end_time=end_time,
        )
        self.db.add(new_test)
        self.db.commit()
        self.db.refresh(new_test)
        return new_test