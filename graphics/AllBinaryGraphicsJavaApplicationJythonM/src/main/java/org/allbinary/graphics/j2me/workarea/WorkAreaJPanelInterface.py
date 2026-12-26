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
# package org.allbinary.graphics.j2me.workarea

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
# from java.awt.event.KeyListener import KeyListener


# Java interface
@java_inherited_overloads
class WorkAreaJPanelInterface(KeyListener):
    

    def getName(self):
        raise NotImplementedError()
    

    def deselect(self):
        raise NotImplementedError()
    

    def select(self):
        raise NotImplementedError()
    

    @java_hints(factor="int")
    def changeZoom(self, factor):
        raise NotImplementedError()
    

    def explodeAll(self):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(increments="int", totalAngle="int")
    def autoRotate(self, increments, totalAngle):
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(numberOfFrames="int", explodeType="int")
    def autoExplode(self, numberOfFrames, explodeType):
        raise NotImplementedError()
    

    # throws Exception
    def autoMirror(self):
        raise NotImplementedError()
    

    def play(self):
        raise NotImplementedError()
    

    def stop(self):
        raise NotImplementedError()
    

    def isPlaying(self):
        raise NotImplementedError()
    

    # throws Exception
    def toDocument(self):
        from ab.org.w3c.dom.Document import Document
        raise NotImplementedError()
# from org.w3c.dom.Document import Document


