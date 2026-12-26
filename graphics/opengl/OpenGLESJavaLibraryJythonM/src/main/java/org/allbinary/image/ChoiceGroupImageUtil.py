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


class ChoiceGroupImageUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ChoiceGroupImageUtil.instance
    

    def init(self):
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        from ab.javax.microedition.lcdui.ChoiceGroupImageFactory import ChoiceGroupImageFactory
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.game.configuration.feature.Features import Features
        features = Features.getInstance()
        choiceGroupFactory = ChoiceGroupImageFactory.getInstance()
        imageArray = choiceGroupFactory.getImageArray()
        if features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL):
            preResourceImageUtil = PreResourceImageUtil.getInstance()
            size = len(imageArray)
            for index in range(0, size):
                imageArray[index] = preResourceImageUtil.encapsulate(imageArray[index])
            choiceGroupFactory.init(imageArray)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(gl="GL")
    def update_j1_1(self, gl):
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        from ab.javax.microedition.khronos.opengles.GL import GL
        from ab.javax.microedition.lcdui.ChoiceGroupImageFactory import ChoiceGroupImageFactory
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.game.configuration.feature.Features import Features
        features = Features.getInstance()
        choiceGroupFactory = ChoiceGroupImageFactory.getInstance()
        imageArray = choiceGroupFactory.getImageArray()
        if features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL):
            preResourceImageUtil = PreResourceImageUtil.getInstance()
            size = len(imageArray)
            for index in range(0, size):
                preResourceImageUtil.updateGL(gl, imageArray[index])
        choiceGroupFactory.init(imageArray)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(graphics="Graphics")
    def update_j1_2(self, graphics):
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        from ab.javax.microedition.lcdui.ChoiceGroupImageFactory import ChoiceGroupImageFactory
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.game.configuration.feature.Features import Features
        features = Features.getInstance()
        choiceGroupFactory = ChoiceGroupImageFactory.getInstance()
        imageArray = choiceGroupFactory.getImageArray()
        if features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL):
            preResourceImageUtil = PreResourceImageUtil.getInstance()
            size = len(imageArray)
            for index in range(0, size):
                preResourceImageUtil.update(graphics, imageArray[index])
        choiceGroupFactory.init(imageArray)

    def update(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "GL" for base in type(args[0]).__mro__)):
            return ChoiceGroupImageUtil.__dict__["update_j1_1"].__get__(self, ChoiceGroupImageUtil)(*args)
        if len(args) == 1:
            return ChoiceGroupImageUtil.__dict__["update_j1_2"].__get__(self, ChoiceGroupImageUtil)(*args)
        implementation = ChoiceGroupImageUtil.__dict__.get("update_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ChoiceGroupImageUtil)(*args)
        return super(ChoiceGroupImageUtil, self).update(*args)
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.ChoiceGroupImageFactory import ChoiceGroupImageFactory
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.game.configuration.feature.Features import Features


def _ChoiceGroupImageUtil_instance():
    return ChoiceGroupImageUtil()

lazy_static(ChoiceGroupImageUtil, "instance", _ChoiceGroupImageUtil_instance)

