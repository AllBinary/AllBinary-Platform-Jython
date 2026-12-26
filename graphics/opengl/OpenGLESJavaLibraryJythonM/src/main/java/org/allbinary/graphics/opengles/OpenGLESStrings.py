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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class OpenGLESStrings(object):
    

    # throws Exception
    @java_hints(gl="GL10")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    @java_hints(gl="GL10", width="int", height="int")
    def initFont(self, gl, width, height):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    # throws Exception
    @java_hints(gl="GL10", width="int", height="int")
    def update(self, gl, width, height):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        raise RuntimeError()
    

    @java_hints(gl="GL10", graphics="Graphics", character="str", x="int", y="int", anchor="int")
    def drawChar(self, gl, graphics, character, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    @java_hints(gl="GL10", graphics="Graphics", data="list[str]", offset="int", length="int", x="int", y="int", anchor="int")
    def drawChars(self, gl, graphics, data, offset, length, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    @java_hints(gl="GL10", graphics="Graphics", string="str", x="int", y="int", anchor="int")
    def drawString(self, gl, graphics, string, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    @java_hints(gl="GL10", graphics="Graphics", string="str", offset="int", len_="int", x="int", y="int", anchor="int")
    def drawSubstring(self, gl, graphics, string, offset, len_, x, y, anchor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise RuntimeError()
    

    @java_hints(ch="str")
    def charWidth(self, ch):
        raise RuntimeError()
    

    @java_hints(ch="list[str]", offset="int", length="int")
    def charsWidth(self, ch, offset, length):
        raise RuntimeError()
    

    @java_hints(string="str")
    def stringWidth_j1(self, string):
        raise RuntimeError()
    

    @java_hints(string="str", offset="int", len_="int")
    def stringWidth_j3(self, string, offset, len_):
        raise RuntimeError()

    def stringWidth(self, *args):
        implementation = OpenGLESStrings.__dict__.get("stringWidth_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLESStrings)(*args)
        return super(OpenGLESStrings, self).stringWidth(*args)
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics


