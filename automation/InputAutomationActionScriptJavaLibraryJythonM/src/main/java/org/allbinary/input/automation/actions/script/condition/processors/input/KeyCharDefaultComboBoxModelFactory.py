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
# package org.allbinary.input.automation.actions.script.condition.processors.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class KeyCharDefaultComboBoxModelFactory(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance():
        from ab.abbot.tester.KeyStrokeMap import KeyStrokeMap
        from ab.org.allbinary.input.KeySingletonFactory import KeySingletonFactory
        defaultComboBoxModel = DefaultComboBoxModel()
        keyArray = KeySingletonFactory.getArray()
        for index in range(0, len(keyArray)):
            nextKey = keyArray[index]
            keyStroke = KeyStroke.getKeyStroke(int(nextKey), 0)
            keyChar = KeyStrokeMap.getChar(keyStroke)
            defaultComboBoxModel.addElement(keyChar)
        return defaultComboBoxModel
# from javax.swing.DefaultComboBoxModel import DefaultComboBoxModel
# from javax.swing.KeyStroke import KeyStroke
# from abbot.tester.KeyStrokeMap import KeyStrokeMap
# from org.allbinary.input.KeySingletonFactory import KeySingletonFactory


