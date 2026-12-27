package com.medincraft.launcher

import android.app.Activity
import android.os.Bundle
import android.widget.Button
import android.widget.TextView

class MainActivity : Activity() {

    private external fun nativeGetStatus(): String

    companion object {
        init {
            System.loadLibrary("medincraft")
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val status = findViewById<TextView>(R.id.statusText)
        val button = findViewById<Button>(R.id.launchButton)

        status.text = nativeGetStatus()

        button.setOnClickListener {
            status.text = nativeGetStatus()
        }
    }
}
