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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.motion.button.TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory import TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory


@java_inherited_overloads
class TouchButtonResourceOpenGLESAnimationInterfaceFactoryInterfaceFactory(TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory):
    

    def __init__(self):
        super(TouchButtonResourceOpenGLESAnimationInterfaceFactoryInterfaceFactory, self).__init__("OpenGL TouchButton Animations")
    

    # throws Exception
    @java_hints(level="int")
    def init(self, level):
        from ab.org.allbinary.image.opengles.OpenGLImageCacheFactory import OpenGLImageCacheFactory
        java_super_call(super(TouchButtonResourceOpenGLESAnimationInterfaceFactoryInterfaceFactory, self), "initImageCache", OpenGLImageCacheFactory.getInstance(), level)
    

    def isFeature(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        if Features.getInstance().isDefault(OpenGLFeatureFactory.getInstance().OPENGL):
            return True
        else:
            return False
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.image.opengles.OpenGLImageCacheFactory import OpenGLImageCacheFactory


