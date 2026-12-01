package com.alkaidlab.sunshine.ui

import android.app.Application
import android.content.Context
import android.content.res.Configuration
import com.alkaidlab.sunshine.R
import java.util.Locale
import org.junit.Assert.assertEquals
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(application = Application::class, sdk = [34])
class SpanishResourcesTest {
    private fun contextFor(language: String): Context {
        val app = RuntimeEnvironment.getApplication()
        val configuration = Configuration(app.resources.configuration)
        configuration.setLocale(Locale.forLanguageTag(language))
        return app.createConfigurationContext(configuration)
    }

    @Test fun spanishNavigationUsesTranslatedResources() {
        val context = contextFor("es")
        assertEquals("Inicio", context.getString(R.string.navigation_dashboard))
        assertEquals("Dispositivos", context.getString(R.string.navigation_pairing))
        assertEquals("PIN de 4 dígitos", context.getString(R.string.pairing_pin_label))
    }

    @Test fun chineseNavigationRemainsAvailable() {
        val context = contextFor("zh")
        assertEquals("首页", context.getString(R.string.navigation_dashboard))
        assertEquals("设备", context.getString(R.string.navigation_pairing))
    }
}
