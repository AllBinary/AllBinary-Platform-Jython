# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.game.configuration

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameConfigurationTextInput(object):
    hashtable = None
    SIMULATOR_IP = None
    SIMULATOR_PORT = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.label = StringUtil.getInstance().EMPTY_STRING
        self.text = StringUtil.getInstance().EMPTY_STRING
    

    @java_hints(label="str", text="str")
    def __init__(self, label, text):
        GameConfigurationTextInput._init_fields(self)
        self.setText(text)
        self.setLabel(label)
        GameConfigurationTextInput.hashtable.put(self.getLabel(), self)
    

    @staticmethod
    @java_hints(textField="TextField")
    def update(textField):
        from ab.javax.microedition.lcdui.TextField import TextField
        anyType = textField.getLabel()
        gameConfigurationTextInput = GameConfigurationTextInput.hashtable.get(anyType)
        gameConfigurationTextInput.setText(textField.getString())
    

    @java_hints(text="str")
    def setText(self, text):
        self.text = text
    

    def getText(self):
        return self.text
    

    @java_hints(label="str")
    def setLabel(self, label):
        self.label = label
    

    def getLabel(self):
        return self.label
    

    @staticmethod
    def getHashtable():
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return GameConfigurationTextInput.hashtable
# from javax.microedition.lcdui.TextField import TextField
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _GameConfigurationTextInput_hashtable():
    from ab.org.allbinary.logic.StdUtil import StdUtil
    from ab.org.allbinary.util.ABHashtable import ABHashtable
    return StdUtil.getInstance().createHashtable()

lazy_static(GameConfigurationTextInput, "hashtable", _GameConfigurationTextInput_hashtable)

def _GameConfigurationTextInput_SIMULATOR_IP():
    return GameConfigurationTextInput("IP: ", "192.168.1.3")

lazy_static(GameConfigurationTextInput, "SIMULATOR_IP", _GameConfigurationTextInput_SIMULATOR_IP)

def _GameConfigurationTextInput_SIMULATOR_PORT():
    return GameConfigurationTextInput("Port: ", "8010")

lazy_static(GameConfigurationTextInput, "SIMULATOR_PORT", _GameConfigurationTextInput_SIMULATOR_PORT)

