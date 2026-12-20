class Helpers:

  def __init__(self):

    self.db = []
    self.cache = {}
    self.next_id = 1


# This is for deduplication. This ensures that the original url does not exist

  def find_existing_url(self, url):

    for item in self.db:
      if item['original_url'] == url and item["is_active"]:
        return item
      elif item["original_url"] == url and not item["is_active"]:
        item["is_active"] = True
        return item

    return None

  def short_code_exists(self, short_code):

    for item in self.db:

      if item["short_code"] == short_code:
        return True

    return False

  def encode_base62(self, number):
    characters = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    short_code = ""

    if number == 0:
      return "0"

    while number > 0:
      remainder = number % 62
      short_code = characters[remainder] + short_code
      number = number // 62

    return short_code

  def generate_uniqueID(self, url):

    unique_id = self.next_id

    short_code = self.encode_base62(unique_id)

    while self.short_code_exists(short_code):

      unique_id += 1
      short_code = self.encode_base62(unique_id)

    self.db.append({
        "id": unique_id,
        "short_code": short_code,
        "original_url": url,
        "is_active": True
    })

    self.next_id += 1

    return short_code

  def push_custom_code(self, short_code, url):
    if self.short_code_exists(short_code):
      print("This short code is already taken.")
      return None

    unique_id = self.next_id

    self.db.append({
        "id": unique_id,
        "short_code": short_code,
        "original_url": url,
        "is_active": True
    })

    self.next_id += 1

    return short_code

  def retrieve_original_url(self, short_code):
    if short_code in self.cache:
      return self.cache[short_code]

    for item in self.db:
      if item["short_code"] == short_code and item["is_active"]:
        self.cache[short_code] = item['original_url']
        return item['original_url']

    return None
