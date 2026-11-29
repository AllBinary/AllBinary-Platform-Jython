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
# package org.allbinary.logic.system.os

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class OperatingSystemInterface(object):
    

    def getName(self):
        raise NotImplementedError()
    

    def getVersion(self):
        raise NotImplementedError()
    

    def getArch(self):
        raise NotImplementedError()
    

    def getCharacterSet(self):
        from ab.org.allbinary.logic.java.character.CharacterSet import CharacterSet
        raise NotImplementedError()
    

    def isOverScan(self):
        raise NotImplementedError()
    

    def getOverScanXPercent(self):
        raise NotImplementedError()
    

    def getOverScanYPercent(self):
        raise NotImplementedError()
    

    def isScalable(self):
        raise NotImplementedError()
    

    def isAutoHide(self):
        raise NotImplementedError()
    

    def toString(self):
        raise NotImplementedError()

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.java.character.CharacterSet import CharacterSet


