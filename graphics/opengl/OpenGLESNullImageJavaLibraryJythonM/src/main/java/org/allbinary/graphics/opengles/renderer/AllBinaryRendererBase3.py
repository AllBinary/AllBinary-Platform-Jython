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
# package org.allbinary.graphics.opengles.renderer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class AllBinaryRendererBase3(object):

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()

    def __init__(self):
        AllBinaryRendererBase3._init_fields(self)
    

    # throws Exception
    @java_hints(gl="GL10")
    def update(self, gl):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        while self.list_.size() > 0:
            openGLESImage = self.list_.removeAt(0)
            if openGLESImage is not None:
                openGLESImage.set(gl)
    

    @java_hints(image="Image")
    def add(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        self.list_.add(image)
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


