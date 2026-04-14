class CodeBuilder:
    def __init__(self, root_name):
        self.root_name = root_name
        self.fields = []

    # Tagastab self, et toetada aheldamist (method chaining):
    # CodeBuilder('Person').add_field('name', '""').add_field('age', '0')
    def add_field(self, name, value):
        self.fields.append((name, value))
        return self

    def __str__(self):
        lines = [f"class {self.root_name}:"]
        if not self.fields:
            lines.append("  pass")
        else:
            lines.append("  def __init__(self):")
            for name, value in self.fields:
                lines.append(f"    self.{name} = {value}")
        return "\n".join(lines)


if __name__ == "__main__":

    cb = CodeBuilder('Person').add_field('name', '""') \
        .add_field('age', '0')
    print(cb)
