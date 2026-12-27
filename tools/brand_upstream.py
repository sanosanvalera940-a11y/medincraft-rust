#!/usr/bin/env python3
"""Apply MEDINCRAFT branding and launcher additions to the pinned Amethyst checkout."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "upstream"

def edit(path, old, new):
    p = ROOT / path
    s = p.read_text(encoding="utf-8")
    if new in s:
        return
    if old not in s:
        raise SystemExit(f"Patch anchor not found in {path}: {old[:90]!r}")
    p.write_text(s.replace(old, new, 1), encoding="utf-8")

# Keep Amethyst/Pojav's existing engine, installers, authentication and mod support.
p = ROOT / "app_pojavlauncher/build.gradle"
s = p.read_text(encoding="utf-8")
s = s.replace('applicationId "org.angelauramc.amethyst"', 'applicationId "com.medincraft.launcher"')
s = s.replace('"org.angelauramc.amethyst.debug"', '"com.medincraft.launcher.debug"')
s = s.replace('"org.angelauramc.amethyst.scoped.gamefolder.debug"', '"com.medincraft.launcher.scoped.gamefolder.debug"')
s = s.replace('"org.angelauramc.amethyst.scoped.controlfolder.debug"', '"com.medincraft.launcher.scoped.controlfolder.debug"')
s = s.replace('"org.angelauramc.amethyst.scoped.gamefolder"', '"com.medincraft.launcher.scoped.gamefolder"')
s = s.replace('"org.angelauramc.amethyst.scoped.controlfolder"', '"com.medincraft.launcher.scoped.controlfolder"')
s = s.replace('"Amethyst (Debug)"', '"MEDINCRAFT (Debug)"')
s = s.replace('"Amethyst"', '"MEDINCRAFT"')
p.write_text(s, encoding="utf-8")

# Replace the upstream launcher icon with a compact MEDINCRAFT mark.
icon = ROOT / "app_pojavlauncher/src/main/res/drawable/medincraft_launcher_icon.xml"
icon.parent.mkdir(parents=True, exist_ok=True)
icon.write_text("""<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp" android:height="108dp"
    android:viewportWidth="108" android:viewportHeight="108">
    <path android:fillColor="#0B1424" android:pathData="M0,0h108v108h-108z"/>
    <path android:fillColor="#00E5CC"
        android:pathData="M18,79V29h13l23,28 23,-28h13v50H76V49L54,76 32,49v30z"/>
</vector>
""", encoding="utf-8")
edit(
    "app_pojavlauncher/src/main/AndroidManifest.xml",
    'android:icon="@mipmap/ic_launcher"\n        android:roundIcon="@mipmap/ic_launcher_round"',
    'android:icon="@drawable/medincraft_launcher_icon"\n        android:roundIcon="@drawable/medincraft_launcher_icon"'
)

# Expose the currently selected Microsoft account to the skin uploader.
edit(
    "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/LauncherActivity.java",
    "    private NotificationManager mNotificationManager;\n",
    "    private NotificationManager mNotificationManager;\n\n"
    "    public net.kdt.pojavlaunch.value.MinecraftAccount getSelectedMinecraftAccount() {\n"
    "        return mAccountSpinner == null ? null : mAccountSpinner.getSelectedAccount();\n"
    "    }\n"
)

# Add a native skin picker/upload action to the existing launcher menu.
edit(
    "app_pojavlauncher/src/main/res/layout/fragment_launcher.xml",
    '''\t\t\t<com.kdt.mcgui.LauncherMenuButton
\t\t\t\tandroid:id="@+id/share_logs_button"''',
    '''\t\t\t<com.kdt.mcgui.LauncherMenuButton
\t\t\t\tandroid:id="@+id/skin_button"
\t\t\t\tstyle="@style/LauncherMenuButton.Universal"
\t\t\t\tandroid:layout_width="match_parent"
\t\t\t\tandroid:drawableStart="@drawable/ic_edit_profile"
\t\t\t\tandroid:text="Change Minecraft skin"
\t\t\t\tapp:layout_constraintTop_toBottomOf="@id/install_jar_button" />

\t\t\t<com.kdt.mcgui.LauncherMenuButton
\t\t\t\tandroid:id="@+id/share_logs_button"'''
)
# Place the existing share-logs row below the new skin row.
p = ROOT / "app_pojavlauncher/src/main/res/layout/fragment_launcher.xml"
s = p.read_text(encoding="utf-8")
share_pos = s.index('android:id="@+id/share_logs_button"')
share_end = s.index('/>', share_pos)
share_block = s[share_pos:share_end]
share_block = share_block.replace(
    'app:layout_constraintTop_toBottomOf="@id/install_jar_button"',
    'app:layout_constraintTop_toBottomOf="@id/skin_button"'
)
s = s[:share_pos] + share_block + s[share_end:]
p.write_text(s, encoding="utf-8")

# Wire file selection and official Minecraft Services skin upload.
edit(
    "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/MainMenuFragment.java",
    "import android.content.Intent;\n",
    "import android.content.Intent;\n"
    "import android.graphics.Bitmap;\n"
    "import android.graphics.BitmapFactory;\n"
    "import android.net.Uri;\n"
    "import androidx.activity.result.ActivityResultLauncher;\n"
    "import androidx.activity.result.contract.ActivityResultContracts;\n"
    "import net.kdt.pojavlaunch.LauncherActivity;\n"
    "import net.kdt.pojavlaunch.value.MinecraftAccount;\n"
    "import java.io.ByteArrayOutputStream;\n"
    "import java.io.DataOutputStream;\n"
    "import java.io.InputStream;\n"
    "import java.io.IOException;\n"
    "import java.net.HttpURLConnection;\n"
    "import java.net.URL;\n"
)
edit(
    "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/MainMenuFragment.java",
    "    private mcVersionSpinner mVersionSpinner;\n",
    "    private mcVersionSpinner mVersionSpinner;\n"
    "    private String selectedSkinVariant = \"classic\";\n"
    "    private final ActivityResultLauncher<String> skinPicker = registerForActivityResult(\n"
    "            new ActivityResultContracts.GetContent(), this::uploadSelectedSkin);\n"
)
edit(
    "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/MainMenuFragment.java",
    "        Button mInstallJarButton = view.findViewById(R.id.install_jar_button);\n",
    "        Button mInstallJarButton = view.findViewById(R.id.install_jar_button);\n"
    "        Button mSkinButton = view.findViewById(R.id.skin_button);\n"
)
edit(
    "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/MainMenuFragment.java",
    "        mEditProfileButton.setOnClickListener(v -> mVersionSpinner.openProfileEditor(requireActivity()));\n",
    "        mEditProfileButton.setOnClickListener(v -> mVersionSpinner.openProfileEditor(requireActivity()));\n"
    "        mSkinButton.setOnClickListener(v -> {\n"
    "            MinecraftAccount account = ((LauncherActivity) requireActivity()).getSelectedMinecraftAccount();\n"
    "            if (account == null || account.isLocal() || !account.isMicrosoft || \"0\".equals(account.accessToken)) {\n"
    "                Toast.makeText(requireContext(), \"Sign in with your Microsoft account first\", Toast.LENGTH_LONG).show();\n"
    "            } else {\n"
    "                new AlertDialog.Builder(requireContext())\n"
    "                        .setTitle(\"Choose skin model\")\n"
    "                        .setItems(new String[]{\"Classic (wide arms)\", \"Slim (narrow arms)\"}, (dialog, which) -> {\n"
    "                            selectedSkinVariant = which == 0 ? \"classic\" : \"slim\";\n"
    "                            skinPicker.launch(\"image/png\");\n"
    "                        }).show();\n"
    "            }\n"
    "        });\n"
)
edit(
    "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/MainMenuFragment.java",
    "    private File getCurrentProfileDirectory() {\n",
    """    private void uploadSelectedSkin(Uri uri) {
        if (uri == null || !isAdded()) return;
        MinecraftAccount account = ((LauncherActivity) requireActivity()).getSelectedMinecraftAccount();
        if (account == null || account.isLocal() || !account.isMicrosoft || "0".equals(account.accessToken)) {
            Toast.makeText(requireContext(), "A valid Microsoft account is required", Toast.LENGTH_LONG).show();
            return;
        }
        final String token = account.accessToken;
        final android.content.Context appContext = requireContext().getApplicationContext();
        new Thread(() -> {
            HttpURLConnection connection = null;
            try {
                Bitmap bitmap;
                try (InputStream input = appContext.getContentResolver().openInputStream(uri)) {
                    if (input == null) throw new IllegalArgumentException("Cannot read selected image");
                    bitmap = BitmapFactory.decodeStream(input);
                }
                if (bitmap == null || !((bitmap.getWidth() == 64 && (bitmap.getHeight() == 64 || bitmap.getHeight() == 32))
                        || (bitmap.getWidth() == 128 && bitmap.getHeight() == 128))) {
                    throw new IllegalArgumentException("Skin must be a PNG sized 64x64, 64x32 or 128x128");
                }
                ByteArrayOutputStream png = new ByteArrayOutputStream();
                bitmap.compress(Bitmap.CompressFormat.PNG, 100, png);
                bitmap.recycle();
                byte[] image = png.toByteArray();
                String boundary = "----MEDINCRAFT" + System.currentTimeMillis();
                connection = (HttpURLConnection) new URL("https://api.minecraftservices.com/minecraft/profile/skins").openConnection();
                connection.setRequestMethod("POST");
                connection.setConnectTimeout(20000);
                connection.setReadTimeout(30000);
                connection.setDoOutput(true);
                connection.setRequestProperty("Authorization", "Bearer " + token);
                connection.setRequestProperty("Content-Type", "multipart/form-data; boundary=" + boundary);
                try (DataOutputStream out = new DataOutputStream(connection.getOutputStream())) {
                    out.writeBytes("--" + boundary + "\\r\\n");
                    out.writeBytes("Content-Disposition: form-data; name=\\"variant\\"\\r\\n\\r\\n" + selectedSkinVariant + "\\r\\n");
                    out.writeBytes("--" + boundary + "\\r\\n");
                    out.writeBytes("Content-Disposition: form-data; name=\\"file\\"; filename=\\"skin.png\\"\\r\\n");
                    out.writeBytes("Content-Type: image/png\\r\\n\\r\\n");
                    out.write(image);
                    out.writeBytes("\\r\\n--" + boundary + "--\\r\\n");
                    out.flush();
                }
                int code = connection.getResponseCode();
                if (code < 200 || code >= 300) {
                    InputStream error = connection.getErrorStream();
                    String detail = "";
                    if (error != null) {
                        ByteArrayOutputStream body = new ByteArrayOutputStream();
                        byte[] buffer = new byte[2048];
                        int count;
                        while ((count = error.read(buffer)) != -1) body.write(buffer, 0, count);
                        detail = body.toString("UTF-8");
                    }
                    throw new IOException("Minecraft Services returned HTTP " + code + " " + detail);
                }
                requireActivity().runOnUiThread(() ->
                        Toast.makeText(requireContext(), "Minecraft skin updated", Toast.LENGTH_LONG).show());
            } catch (Exception error) {
                if (isAdded()) requireActivity().runOnUiThread(() ->
                        Toast.makeText(requireContext(), "Skin upload failed: " + error.getMessage(), Toast.LENGTH_LONG).show());
            } finally {
                if (connection != null) connection.disconnect();
            }
        }, "MEDINCRAFT-SkinUpload").start();
    }

    private File getCurrentProfileDirectory() {
"""
)
print("MEDINCRAFT upstream patches applied")

# MEDINCRAFT home screen: keep the upstream launch and profile controls.
layout = ROOT / "app_pojavlauncher/src/main/res/layout/fragment_launcher.xml"
layout.write_text("""<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout
 xmlns:android="http://schemas.android.com/apk/res/android"
 xmlns:app="http://schemas.android.com/apk/res-auto"
 android:id="@+id/fragment_menu_main"
 android:layout_width="match_parent" android:layout_height="match_parent"
 android:background="#0B1424">
 <ScrollView android:layout_width="match_parent" android:layout_height="0dp"
  app:layout_constraintTop_toTopOf="parent"
  app:layout_constraintBottom_toTopOf="@id/mc_version_spinner">
  <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
   android:orientation="vertical" android:padding="16dp">
   <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
    android:text="MEDINCRAFT" android:textSize="32sp" android:textStyle="bold"
    android:textColor="#00E5CC" android:paddingTop="12dp"/>
   <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
    android:text="JAVA  /  MOBILE LAUNCHER" android:textColor="#A9B9CC"
    android:textSize="12sp" android:paddingBottom="24dp"/>
   <com.kdt.mcgui.LauncherMenuButton android:id="@+id/skin_button"
    style="@style/LauncherMenuButton.Universal" android:layout_width="match_parent"
    android:drawableStart="@drawable/ic_edit_profile" android:text="Скины"/>
   <com.kdt.mcgui.LauncherMenuButton android:id="@+id/custom_control_button"
    style="@style/LauncherMenuButton.Universal" android:layout_width="match_parent"
    android:drawableStart="@drawable/ic_menu_custom_controls" android:text="Управление"/>
   <com.kdt.mcgui.LauncherMenuButton android:id="@+id/install_jar_button"
    style="@style/LauncherMenuButton.Universal" android:layout_width="match_parent"
    android:drawableStart="@drawable/ic_menu_install_jar" android:text="Установить мод / JAR"/>
   <com.kdt.mcgui.LauncherMenuButton android:id="@+id/open_files_button"
    style="@style/LauncherMenuButton.Universal" android:layout_width="match_parent"
    android:drawableStart="@drawable/ic_folder" android:text="Папка игры"/>
   <com.kdt.mcgui.LauncherMenuButton android:id="@+id/share_logs_button"
    style="@style/LauncherMenuButton.Universal" android:layout_width="match_parent"
    android:drawableStart="@android:drawable/ic_menu_share" android:text="Журнал"/>
   <com.kdt.mcgui.LauncherMenuButton android:id="@+id/news_button"
    style="@style/LauncherMenuButton.Universal" android:layout_width="match_parent"
    android:drawableStart="@drawable/ic_menu_news" android:text="Справка"/>
   <com.kdt.mcgui.LauncherMenuButton android:id="@+id/discord_button"
    style="@style/LauncherMenuButton.Universal" android:layout_width="match_parent"
    android:drawableStart="@drawable/ic_discord" android:text="Discord"/>
  </LinearLayout>
 </ScrollView>
 <com.kdt.mcgui.mcVersionSpinner android:id="@+id/mc_version_spinner"
  android:layout_width="0dp" android:layout_height="@dimen/_52sdp"
  android:background="@android:color/transparent" android:drawableEnd="@drawable/spinner_arrow"
  app:drawableEndSize="@dimen/padding_heavy" app:drawableStartIntegerScaling="true"
  app:drawableStartSize="@dimen/_36sdp" app:drawableEndPadding="@dimen/_1sdp"
  app:layout_constraintBottom_toTopOf="@id/play_button"
  app:layout_constraintEnd_toStartOf="@id/edit_profile_button"
  app:layout_constraintStart_toStartOf="parent"/>
 <ImageButton android:id="@+id/edit_profile_button"
  android:layout_width="@dimen/_52sdp" android:layout_height="@dimen/_52sdp"
  android:background="?android:attr/selectableItemBackground" android:src="@drawable/ic_edit_profile"
  android:contentDescription="Редактировать сборку"
  app:layout_constraintBottom_toBottomOf="@id/mc_version_spinner"
  app:layout_constraintEnd_toEndOf="parent" app:layout_constraintTop_toTopOf="@id/mc_version_spinner"/>
 <com.kdt.mcgui.MineButton android:id="@+id/play_button"
  android:layout_width="match_parent" android:layout_height="@dimen/_62sdp"
  android:layout_marginHorizontal="@dimen/_17sdp" android:layout_marginBottom="@dimen/_15sdp"
  android:text="ИГРАТЬ" android:backgroundTint="#008F83"
  app:layout_constraintBottom_toBottomOf="parent"/>
</androidx.constraintlayout.widget.ConstraintLayout>
""", encoding="utf-8")

# Enable the existing local profile flow without requiring a Microsoft login.
base = "app_pojavlauncher/src/main/java/net/kdt/pojavlaunch/fragments/"
edit(base + "SelectAuthFragment.java",
     "hasNoOnlineProfileDialog(requireActivity(), () -> Tools.swapFragment(requireActivity(), LocalLoginFragment.class, LocalLoginFragment.TAG, null))",
     "Tools.swapFragment(requireActivity(), LocalLoginFragment.class, LocalLoginFragment.TAG, null)")
edit(base + "LocalLoginFragment.java",
     """        if (!hasOnlineProfile()){
            Tools.swapFragment(requireActivity(), MainMenuFragment.class, MainMenuFragment.TAG, null);
        }
""",
     "        // Local profiles do not require an online account.\n")
# Permit local profiles to access the game folder and compatible mod installer.
edit(base + "MainMenuFragment.java",
     "if (hasOnlineProfile()) {",
     "if (hasOnlineProfile() || (\u0028LauncherActivity) requireActivity()).getSelectedMinecraftAccount() != null) {")
edit(base + "MainMenuFragment.java",
     "else if (!hasOnlineProfile()) {",
     "else if (!hasOnlineProfile() && ((LauncherActivity) requireActivity()).getSelectedMinecraftAccount() == null) {")

# MEDINCRAFT UI v2: native dashboard, independent of the upstream menu styling.
res = ROOT / "app_pojavlauncher/src/main/res"
drawable = res / "drawable"
(drawable / "medin_card.xml").write_text("""<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
 <solid android:color="#192638"/><corners android:radius="22dp"/>
 <stroke android:width="1dp" android:color="#30435A"/>
</shape>""", encoding="utf-8")


(drawable / "medin_action.xml").write_text("""<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
 <solid android:color="#20D8B5"/><corners android:radius="18dp"/>
</shape>""", encoding="utf-8")
(drawable / "medin_tile.xml").write_text("""<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">
 <solid android:color="#223249"/><corners android:radius="14dp"/>
</shape>""", encoding="utf-8")
p = res / "layout/fragment_launcher.xml"
s = p.read_text(encoding="utf-8")
start = s.index(' <ScrollView ')
end = s.index(' <com.kdt.mcgui.mcVersionSpinner', start)
s = s[:start] + """
 <ScrollView android:layout_width="0dp" android:layout_height="0dp"
  android:fillViewport="true" android:clipToPadding="false"
  app:layout_constraintTop_toTopOf="parent"
  app:layout_constraintStart_toStartOf="parent" app:layout_constraintEnd_toEndOf="parent"
  app:layout_constraintBottom_toTopOf="@id/mc_version_spinner">
  <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
   android:orientation="vertical" android:padding="20dp">
   <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
    android:text="MEDINCRAFT" android:textColor="#F3F8FF" android:textSize="32sp"
    android:fontFamily="sans-serif-black" android:letterSpacing="0.04"/>
   <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
    android:text="JAVA  •  MOBILE EDITION" android:textColor="#20D8B5" android:textSize="12sp"
    android:letterSpacing="0.14" android:layout_marginBottom="22dp"/>
   <LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"
    android:orientation="vertical" android:background="@drawable/medin_card" android:padding="18dp">
    <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
     android:text="ЦЕНТР ИГРЫ" android:textColor="#20D8B5" android:textSize="12sp" android:letterSpacing="0.12"/>
    <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
     android:text="Твоя сборка" android:textColor="#F3F8FF" android:textSize="25sp" android:textStyle="bold"/>
    <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
     android:text="Выбери версию ниже и запускай игру" android:textColor="#B6C7D9" android:textSize="14sp"/>
   </LinearLayout>
   <TextView android:layout_width="match_parent" android:layout_height="wrap_content"
    android:text="ИНСТРУМЕНТЫ" android:textColor="#B6C7D9" android:textSize="12sp"
    android:letterSpacing="0.12" android:layout_marginTop="22dp" android:layout_marginBottom="8dp"/>
""" + s[end:]
# Replace the old menu rows with our own compact rounded controls.
rows = ""
for ident, label in [
    ("skin_button", "Скины"), ("custom_control_button", "Управление"),
    ("install_jar_button", "Установить мод"), ("open_files_button", "Папка игры"),
    ("share_logs_button", "Журнал"), ("news_button", "Справка"),
    ("discord_button", "Discord")]:
    rows += f'''   <Button android:id="@+id/{ident}" android:layout_width="match_parent"
    android:layout_height="52dp" android:layout_marginBottom="8dp"
    android:background="@drawable/medin_tile" android:backgroundTint="@null"
    android:text="{label}" android:textAllCaps="false" android:gravity="center_vertical|start"
    android:paddingStart="18dp" android:textColor="#F3F8FF" android:textSize="16sp"/>
'''
rows += "  </LinearLayout>\n </ScrollView>\n"
pos = s.index(' <com.kdt.mcgui.mcVersionSpinner')
s = s[:pos] + rows + s[pos:]
s = s.replace('android:background="#0B1424"', 'android:background="#0D1726"')
s = s.replace('android:text="ИГРАТЬ" android:backgroundTint="#008F83"', 'android:text="ИГРАТЬ" android:background="@drawable/medin_action" android:backgroundTint="@null" android:textColor="#0D1726" android:textStyle="bold"')
p.write_text(s, encoding="utf-8")
# Match the surrounding account bar to the new dashboard.
p = res / "layout/activity_pojav_launcher.xml"
s = p.read_text(encoding="utf-8")
s = s.replace('android:background="@android:color/transparent"', 'android:background="#0D1726"', 1)
p.write_text(s, encoding="utf-8")

# Remove the upstream purple account progress line and match the dashboard.
p = ROOT / "app_pojavlauncher/src/main/java/com/kdt/mcgui/mcAccountSpinner.java"
s = p.read_text(encoding="utf-8")
s = s.replace("setBackgroundColor(getResources().getColor(R.color.background_status_bar));",
              "setBackgroundColor(0xff0d1726);")
s = s.replace("mLoginBarPaint.setColor(getResources().getColor(R.color.minebutton_color));",
              "mLoginBarPaint.setColor(0xff20d8b5);")
p.write_text(s, encoding="utf-8")
