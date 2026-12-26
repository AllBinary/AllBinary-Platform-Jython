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
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLImageSpecificFactory(object):
    instance = None

    def _init_fields(self):
        self.imageFactory = OpenGLImageFactory.NULL_OPENGL_IMAGE_FACTORY
        self.updating = False

    def __init__(self):
        OpenGLImageSpecificFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OpenGLImageSpecificFactory.instance
    

    @java_hints(imageFactory="OpenGLImageFactory")
    def setImageFactory(self, imageFactory):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.imageFactory = imageFactory
        PreLogUtil.put(unicode(StringMaker().append("Selected Image Factory: ").append(StringUtil.getInstance().toString(self.imageFactory))), self, "setImageFactory")
    

    def getImageFactory(self):
        return self.imageFactory
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.image.opengles.OpenGLImageFactory import OpenGLImageFactory


def _OpenGLImageSpecificFactory_instance():
    return OpenGLImageSpecificFactory()

lazy_static(OpenGLImageSpecificFactory, "instance", _OpenGLImageSpecificFactory_instance)

