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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PreResourceImageUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return PreResourceImageUtil.instance
    

    @java_hints(image="Image")
    def encapsulate(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        return image
    

    @java_hints(gl="GL", image="Image")
    def updateGL(self, gl, image):
        from ab.javax.microedition.khronos.opengles.GL import GL
        from ab.javax.microedition.lcdui.Image import Image
        pass
    

    @java_hints(graphics="Graphics", image="Image")
    def update(self, graphics, image):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        pass
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image


def _PreResourceImageUtil_instance():
    return PreResourceImageUtil()

lazy_static(PreResourceImageUtil, "instance", _PreResourceImageUtil_instance)

