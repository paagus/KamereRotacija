package com.tvojprojekt.kamererotacija

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.activity.result.contract.ActivityResultContracts
import androidx.appcompat.app.AppCompatActivity
import androidx.lifecycle.lifecycleScope
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.isActive
import kotlinx.coroutines.launch
import java.io.BufferedReader
import java.io.InputStreamReader

class MainActivity : AppCompatActivity() {

    private var listaKamera = listOf<String>()
    private var rotacijaJob: Job? = null
    private var jePokrenuto = false

    private lateinit var tvStatus: TextView
    private lateinit var btnStartStop: Button
    private lateinit var etMinute: EditText

    private val odaberiDatotekuLauncher = registerForActivityResult(ActivityResultContracts.GetContent()) { uri: Uri? ->
        uri?.let {
            parsirajM3uDatoteku(it)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        tvStatus = findViewById(R.id.tvStatus)
        btnStartStop = findViewById(R.id.btnStartStop)
        etMinute = findViewById(R.id.etMinute)
        val btnOdaberiDatoteku: Button = findViewById(R.id.btnOdaberiDatoteku)

        btnOdaberiDatoteku.setOnClickListener {
            odaberiDatotekuLauncher.launch("*/*")
        }

        btnStartStop.setOnClickListener {
            if (jePokrenuto) {
                zaustaviRotaciju()
            } else {
                pokreniRotaciju()
            }
        }
    }

    private fun parsirajM3uDatoteku(uri: Uri) {
        val ucitaniLinkovi = mutableListOf<String>()
        try {
            contentResolver.openInputStream(uri)?.use { inputStream ->
                BufferedReader(InputStreamReader(inputStream)).use { reader ->
                    var linija: String?
                    while (reader.readLine().also { linija = it } != null) {
                        val ociscenaLinija = linija!!.trim()
                        if (ociscenaLinija.isNotEmpty() && !ociscenaLinija.startsWith("#")) {
                            ucitaniLinkovi.add(ociscenaLinija)
                        }
                    }
                }
            }

            if (ucitaniLinkovi.isNotEmpty()) {
                listaKamera = ucitaniLinkovi
                tvStatus.text = "Učitano kamera: ${listaKamera.size}"
                btnStartStop.isEnabled = true
            } else {
                Toast.makeText(this, "Datoteka ne sadrži valjane linkove!", Toast.LENGTH_SHORT).show()
            }
        } catch (e: Exception) {
            Toast.makeText(this, "Greška pri čitanju datoteke: ${e.message}", Toast.LENGTH_LONG).show()
        }
    }

    private fun pokreniRotaciju() {
        val minuteTekst = etMinute.text.toString()
        val minute = minuteTekst.toLongOrNull() ?: 1L
        val vrijemeCekanjaMs = minute * 60 * 1000L

        jePokrenuto = true
        btnStartStop.text = "Zaustavi rotaciju"

        rotacijaJob = lifecycleScope.launch {
            var trenutniIndex = 0
            while (isActive) {
                val urlKamere = listaKamera[trenutniIndex]
                otvoriUVlcPlayeru(urlKamere, trenutniIndex + 1)
                delay(vrijemeCekanjaMs)
                trenutniIndex = (trenutniIndex + 1) % listaKamera.size
            }
        }
    }

    private fun zaustaviRotaciju() {
        rotacijaJob?.cancel()
        jePokrenuto = false
        btnStartStop.text = "Pokreni rotaciju"
        tvStatus.text = "Rotacija zaustavljena. Učitano kamera: ${listaKamera.size}"
    }

    private fun otvoriUVlcPlayeru(streamUrl: String, brojKamere: Int) {
        try {
            val vlcIntent = Intent(Intent.ACTION_VIEW).apply {
                setPackage("org.videolan.vlc")
                setDataAndType(Uri.parse(streamUrl), "video/*")
                putExtra("title", "Kamera $brojKamere")
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            }
            startActivity(vlcIntent)
        } catch (e: Exception) {
            Toast.makeText(this, "VLC nije instaliran na uređaju!", Toast.LENGTH_LONG).show()
            zaustaviRotaciju()
        }
    }
}
