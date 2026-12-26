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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLFeatureUtil(object):
    instance = None

    def _init_fields(self):
        if "anyThreed" not in vars(self): self.anyThreed = False
    

    @staticmethod
    def getInstance():
        return OpenGLFeatureUtil.instance
    

    def __init__(self):
        from ab.org.allbinary.graphics.opengles.OpenGLConfiguration import OpenGLConfiguration
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.game.configuration.feature.Features import Features
        OpenGLFeatureUtil._init_fields(self)
        openGLConfiguration = OpenGLConfiguration.getInstance()
        features = Features.getInstance()
        openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        self.anyThreed = java_predicate(openGLConfiguration, "isOpenGL") and (features.isFeature(openGLFeatureFactory.OPENGL_2D_AND_3D) or features.isFeature(openGLFeatureFactory.OPENGL_3D))
    

    def isAnyThreed(self):
        return self.anyThreed
# from org.allbinary.game.configuration.feature.Features import Features


def _OpenGLFeatureUtil_instance():
    return OpenGLFeatureUtil()

lazy_static(OpenGLFeatureUtil, "instance", _OpenGLFeatureUtil_instance)

