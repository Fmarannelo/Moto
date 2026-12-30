#!/bin/bash
# Build manual sem Gradle: aapt2 + javac + d8 + zipalign + apksigner
# v1.6: inclui res/raw/radares.json (3 camadas), danger1/2.wav e libs/*.aar.
set -e
cd "$(dirname "$0")"

export JAVA_HOME="${JAVA_HOME:-$HOME/workspace/tools/jdk-17.0.21.1+2}"
ANDROID_HOME="${ANDROID_HOME:-$HOME/workspace/tools/android-sdk}"
BT="$ANDROID_HOME/build-tools/34.0.0"
ANDROID_JAR="$ANDROID_HOME/platforms/android-35/android.jar"
export PATH="$JAVA_HOME/bin:$PATH"

rm -rf build
mkdir -p build/classes build/dex build/gen build/libs

echo "== bibliotecas (AAR) =="
LIB_JARS=""
RES_ZIPS=""
for aar in libs/*.aar; do
  nome="$(basename "$aar" .aar)"
  mkdir -p "build/libs/$nome"
  unzip -qo "$aar" -d "build/libs/$nome"
  LIB_JARS="$LIB_JARS build/libs/$nome/classes.jar"
  if [ -d "build/libs/$nome/res" ]; then
    "$BT/aapt2" compile --dir "build/libs/$nome/res" -o "build/libs/$nome-res.zip"
    RES_ZIPS="$RES_ZIPS -R build/libs/$nome-res.zip"
  fi
done
echo "jars:$LIB_JARS"

echo "== aapt2 link (manifesto + recursos) =="
"$BT/aapt2" compile --dir res -o build/app-res.zip
"$BT/aapt2" link \
  -o build/base.apk \
  -I "$ANDROID_JAR" \
  --manifest AndroidManifest.xml \
  --java build/gen \
  --extra-packages com.google.android.gms.base:com.google.android.gms.common:androidx.core \
  --auto-add-overlay \
  --min-sdk-version 26 \
  --target-sdk-version 35 \
  $RES_ZIPS \
  build/app-res.zip

echo "== javac =="
find src build/gen -name "*.java" > build/sources.txt
CP="$(echo $LIB_JARS | tr ' ' ':')"
javac -encoding UTF-8 -source 8 -target 8 -bootclasspath "$ANDROID_JAR" -cp "$CP" \
  -d build/classes @build/sources.txt

echo "== d8 (dex) =="
"$BT/d8" --lib "$ANDROID_JAR" --min-api 26 \
  --output build/dex \
  $(find build/classes -name "*.class") $LIB_JARS

echo "== empacotar =="
cp build/base.apk build/unsigned.apk
cd build/dex && zip -q ../unsigned.apk classes*.dex && cd ../..
"$BT/zipalign" -f 4 build/unsigned.apk build/aligned.apk

echo "== assinar (debug) =="
# A MESMA chave assina o app do relogio (alerta-relogio-app): o Data
# Layer so entrega mensagem entre apps de mesmo pacote E assinatura.
if [ ! -f debug.keystore ]; then
  keytool -genkeypair -keystore debug.keystore -storepass android -keypass android \
    -alias androiddebugkey -keyalg RSA -keysize 2048 -validity 10000 \
    -dname "CN=Android Debug,O=Android,C=US" >/dev/null 2>&1
fi
"$BT/apksigner" sign --ks debug.keystore --ks-pass pass:android \
  --out motocomputador-v1.6.apk build/aligned.apk

echo "OK: $(pwd)/motocomputador-v1.6.apk"
ls -lh motocomputador-v1.6.apk
