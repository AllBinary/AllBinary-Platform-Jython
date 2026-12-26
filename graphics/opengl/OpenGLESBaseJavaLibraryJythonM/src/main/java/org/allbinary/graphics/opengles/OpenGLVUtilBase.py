# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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


class OpenGLVUtilBase(object):
    

    @java_hints(gl="GL10", target="int", pname="int", param="int")
    def glTexEnvix(self, gl, target, pname, param):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
    

    @java_hints(gl="GL10", target="int", pname="int", param="int")
    def glTexParameterix(self, gl, target, pname, param):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
    

    @java_hints(gl="GL10", textureId="int", target="int", generateMipMap="bool")
    def glGenerateMipmap(self, gl, textureId, target, generateMipMap):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        pass
# from javax.microedition.khronos.opengles.GL10 import GL10


