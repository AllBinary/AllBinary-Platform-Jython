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



class KeyNameDefaultComboBoxModelFactory(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.input.KeySingletonFactory import KeySingletonFactory
        defaultComboBoxModel = DefaultComboBoxModel()
        keyArray = KeySingletonFactory.getArray()
        for index in range(0, len(keyArray)):
            keyAsString = KeyEvent.getKeyText(keyArray[index])
            defaultComboBoxModel.addElement(keyAsString)
        return defaultComboBoxModel
# from java.awt.event.KeyEvent import KeyEvent
# from javax.swing.DefaultComboBoxModel import DefaultComboBoxModel
# from org.allbinary.input.KeySingletonFactory import KeySingletonFactory


