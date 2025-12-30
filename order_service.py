class OrderService:

    def __init__(self, repository):
        self.repository = repository

    def create_order(self, user_id, amount):

        if user_id <= 0:
            raise ValueError("Geçersiz kullanıcı")

        if amount <= 0:
            raise ValueError("Geçersiz fiyat")

        self.repository.save_order(user_id, amount)

        return {"message": "Sipariş oluşturuldu"}
