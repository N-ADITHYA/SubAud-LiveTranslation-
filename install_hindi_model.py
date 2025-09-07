import argostranslate.package
import argostranslate.translate

# Download and install the English to Hindi model
argostranslate.package.update_package_index()
argostranslate.package.install_from_path("Z:/voskP/argos_models/translate-en_hi-1_1.argosmodel")

print("✅ Hindi translation model installed successfully!")
