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


#OpenGLNone
class SWTJOGLProcessor(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return SWTJOGLProcessor.instance
    

    def init(self, display, comp):
        pass
    

    def isHolderCreated(self):
        return True
    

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
    

    def isPortraitRatioProcessor(self):
        return True
    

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


def _SWTJOGLProcessor_instance():
    return SWTJOGLProcessor()

lazy_static(SWTJOGLProcessor, "instance", _SWTJOGLProcessor_instance)

