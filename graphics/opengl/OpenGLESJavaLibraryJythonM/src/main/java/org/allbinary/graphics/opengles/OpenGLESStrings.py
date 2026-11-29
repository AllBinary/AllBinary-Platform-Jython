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
# package org.allbinary.graphics.opengles

from __future__ import absolute_import, division, print_function, unicode_literals



class OpenGLESStrings(object):
    

    # throws Exception
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    def initFont(self, gl, width, height):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    # throws Exception
    def update(self, gl, width, height):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    def drawChar(self, gl, graphics, character, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    def drawChars(self, gl, graphics, data, offset, length, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    def drawString(self, gl, graphics, string, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    def drawSubstring(self, gl, graphics, string, offset, len_, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    def charWidth(self, ch):
        raise RuntimeError()
    

    def charsWidth(self, ch, offset, length):
        raise RuntimeError()
    

    def stringWidth_j1(self, string):
        raise RuntimeError()
    

    def stringWidth_j3(self, string, offset, len_):
        raise RuntimeError()

    def stringWidth(self, *args):
        implementation = OpenGLESStrings.__dict__.get("stringWidth_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLESStrings)(*args)
        return super(OpenGLESStrings, self).stringWidth(*args)
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics


