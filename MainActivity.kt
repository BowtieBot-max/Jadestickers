package com.jade.jadestickers

import org.kivy.android.PythonActivity
import android.content.Intent
import android.os.Bundle

class MainActivity : PythonActivity() {

    fun addToWhatsApp() {
        val intent = Intent("com.whatsapp.intent.action.ENABLE_STICKER_PACK")
        intent.putExtra("sticker_pack_id", "jade_pack_01")
        intent.putExtra("sticker_pack_authority", "com.jade.jadestickers.stickers")
        intent.putExtra("sticker_pack_name", "Jade Stickers")
        startActivity(intent)
    }
}