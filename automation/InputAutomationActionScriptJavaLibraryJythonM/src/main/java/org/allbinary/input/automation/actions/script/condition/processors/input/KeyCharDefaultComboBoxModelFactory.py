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
            defaultComboBoxModel.addElement(unicode(keyChar))
        return defaultComboBoxModel
# from javax.swing.DefaultComboBoxModel import DefaultComboBoxModel
# from javax.swing.KeyStroke import KeyStroke
# from abbot.tester.KeyStrokeMap import KeyStrokeMap
# from org.allbinary.input.KeySingletonFactory import KeySingletonFactory


