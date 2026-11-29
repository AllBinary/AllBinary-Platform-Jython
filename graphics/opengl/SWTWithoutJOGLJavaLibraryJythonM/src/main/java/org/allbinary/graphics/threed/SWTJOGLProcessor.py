# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.graphics.threed

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#SWTWithoutJOGL
class SWTJOGLProcessor(object):
    instance = None

    def _init_fields(self):
        _java_listener_owner = self
        class _JavaListenerN65771(GLHolder):
                


            def run(self, renderer):
                pass
        self.glHolder = _JavaListenerN65771()
            

    def __init__(self):
        SWTJOGLProcessor._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SWTJOGLProcessor.instance
    

    def init(self, display, comp):
        pass
    

    def isHolderCreated(self):
        return self.glHolder.isCreated
    

    def setRenderer(self, renderer):
        pass
    

    def isJOGL(self):
        return False
    

    def createSurface(self):
        pass
    

    def onSurfaceCreated(self):
        pass
    

    def onSurfaceChangedForEvent(self, event):
        pass
    

    def onSurfaceChanged(self):
        pass
    

    def onSurfaceChangedWH(self, width, height):
        pass
    

    def addListener(self):
        pass
    

    def addListeners(self, midlet):
        from ab.javax.microedition.midlet.MIDlet import MIDlet
        pass
    

    def run(self):
        pass
    

    def clear(self):
        pass
    

    def setCustom(self, width, height, ratio):
        pass
    

    def setRatioProcessor(self, ratioProcessor):
        pass
    

    def charWidth(self, font, ch):
        from ab.javax.microedition.lcdui.Font import Font
        raise RuntimeError()
    

    def charsWidth(self, font, ch, offset, length):
        from ab.javax.microedition.lcdui.Font import Font
        raise RuntimeError()
    

    def stringWidth(self, font, str_):
        from ab.javax.microedition.lcdui.Font import Font
        raise RuntimeError()
    

    def substringWidth(self, font, str_, offset, len_):
        from ab.javax.microedition.lcdui.Font import Font
        raise RuntimeError()
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.midlet.MIDlet import MIDlet
from ab.org.allbinary.graphics.threed.GLHolder import GLHolder


def _SWTJOGLProcessor_instance():
    return SWTJOGLProcessor()

lazy_static(SWTJOGLProcessor, "instance", _SWTJOGLProcessor_instance)

