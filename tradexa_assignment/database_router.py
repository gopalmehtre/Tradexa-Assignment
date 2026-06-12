class DatabaseRouter:
    """
    Routes:
      - users app  → 'default'   (users_db.sqlite3)
      - products app → 'products_db' (products_db.sqlite3)
      - everything else (auth, sessions, admin …) → 'default'
    """

    PRODUCTS_APP = 'products'

    def db_for_read(self, model, **hints):
        if model._meta.app_label == self.PRODUCTS_APP:
            return 'products_db'
        return 'default'

    def db_for_write(self, model, **hints):
        if model._meta.app_label == self.PRODUCTS_APP:
            return 'products_db'
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        # Allow relations within the same database
        db_set = {'default', 'products_db'}
        if obj1._meta.app_label == self.PRODUCTS_APP and obj2._meta.app_label == self.PRODUCTS_APP:
            return True
        if obj1._meta.app_label != self.PRODUCTS_APP and obj2._meta.app_label != self.PRODUCTS_APP:
            return True
        return False

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == self.PRODUCTS_APP:
            return db == 'products_db'
        return db == 'default'
