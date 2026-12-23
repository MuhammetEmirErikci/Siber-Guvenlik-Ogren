plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// Tek kaynak: web/index.html. Derleme aninda assets'e kopyalanir.
val copyWeb = tasks.register<Copy>("copyWebAsset") {
    from(rootProject.file("../web/index.html"))
    into(layout.projectDirectory.dir("src/main/assets"))
}

// Tek kaynak: app/assets/icon.png (Windows surumuyle ayni ikon).
val copyIcon = tasks.register<Copy>("copyLauncherIcon") {
    from(rootProject.file("../app/assets/icon.png"))
    into(layout.projectDirectory.dir("src/main/res/mipmap-xxxhdpi"))
    rename { "ic_launcher.png" }
}

android {
    namespace = "com.muhammetemir.siberguvenlik"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.muhammetemir.siberguvenlik"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = "1.0.0"
    }

    buildTypes {
        debug {
            isMinifyEnabled = false
        }
        release {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions {
        jvmTarget = "17"
    }

    packaging {
        resources.excludes += "/META-INF/{AL2.0,LGPL2.1}"
    }
}

tasks.named("preBuild") { dependsOn(copyWeb, copyIcon) }
