use jni::JNIEnv;
use jni::objects::JObject;
use jni::sys::jstring;

#[no_mangle]
pub extern "system" fn Java_com_medincraft_launcher_MainActivity_nativeGetStatus(
    mut env: JNIEnv,
    _this: JObject,
) -> jstring {
    let message = "Rust подключён успешно! medincraft готовится к запуску.";

    env.new_string(message)
        .expect("Не удалось создать Java String")
        .into_raw()
}
