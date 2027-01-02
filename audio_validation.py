def is_mp3_audio(data):
    if len(data) < 4:
        return False

    offset = 0
    if data.startswith(b"ID3"):
        if len(data) < 10:
            return False
        size_bytes = data[6:10]
        if any(byte & 0x80 for byte in size_bytes):
            return False
        tag_size = (
            (size_bytes[0] << 21)
            | (size_bytes[1] << 14)
            | (size_bytes[2] << 7)
            | size_bytes[3]
        )
        offset = 10 + tag_size + (10 if data[5] & 0x10 else 0)

    if offset + 4 > len(data):
        return False

    first, second, third = data[offset : offset + 3]
    if first != 0xFF or second & 0xE0 != 0xE0:
        return False

    version = (second >> 3) & 0x03
    layer = (second >> 1) & 0x03
    bitrate_index = (third >> 4) & 0x0F
    sample_rate_index = (third >> 2) & 0x03
    return version != 0x01 and layer != 0x00 and bitrate_index not in (0x00, 0x0F) and sample_rate_index != 0x03
