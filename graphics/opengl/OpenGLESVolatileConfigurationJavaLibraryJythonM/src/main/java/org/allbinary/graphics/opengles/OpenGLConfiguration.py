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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OpenGLConfiguration(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.opengl = False
        self.type_ = OpenGLFeatureFactory.getInstance().OPENGL_AS_GAME_THREAD
        self.imageColor = OpenGLFeatureFactory.getInstance().IMAGE_COLOR_DEPTH_4444
        self.color = OpenGLFeatureFactory.getInstance().IMAGE_COLOR_DEPTH_4444
        self.versionSelector = OpenGLFeatureFactory.getInstance().OPENGL_AUTO_SELECT
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if OpenGLConfiguration.instance is NullUtil.getInstance().NULL_OBJECT:
            OpenGLConfiguration.instance = OpenGLConfiguration()
        return OpenGLConfiguration.instance
    

    def __init__(self):
        OpenGLConfiguration._init_fields(self)
    

    def write(self):
        pass
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        features = Features.getInstance()
        if ChangedGameFeatureListener.getInstance().isChangedFeature(MainFeatureFactory.getInstance().STATIC):
            if java_predicate(self, "isOpenGL"):
                if not (features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)):
                    self.logUtil.putF("Turning on OpenGL", self, self.commonStrings.INIT)
                    features.addDefault(OpenGLFeatureFactory.getInstance().OPENGL)
                    self.logUtil.putF("Using OpenGL Type Feature: " + java_str(self.getType()), self, self.commonStrings.INIT)
                    features.addDefault(self.getType())
                    self.logUtil.putF("Using OpenGL ImageColor Feature: " + java_str(self.getImageColor()), self, self.commonStrings.INIT)
                    features.addDefault(self.getImageColor())
                    self.logUtil.putF("Using OpenGL Color Feature: " + java_str(self.getColor()), self, self.commonStrings.INIT)
                    features.addDefault(self.getColor())
                    self.logUtil.putF("Using OpenGL Version Selector Feature: " + java_str(self.getVersionSelector()), self, self.commonStrings.INIT)
                    features.addDefault(self.getVersionSelector())
            else:
                self.logUtil.putF("OpenGL is Off", self, self.commonStrings.INIT)
        else:
            if java_predicate(self, "isOpenGL") and not (features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)):
                PreLogUtil.put("OpenGL is set but not Enabled since Statics where not cleared (Reboot or Complete exit is Required)", self, self.commonStrings.INIT)
        PreLogUtil.put(unicode(self), self, self.commonStrings.INIT)
    

    # throws Exception
    @java_hints(gameFeature="Feature", colorLocked="bool")
    def update(self, gameFeature, colorLocked):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        from ab.org.allbinary.game.configuration.feature.Features import Features
        features = Features.getInstance()
        openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        modified = False
        if gameFeature is openGLFeatureFactory.OPENGL:
            if features.isFeature(gameFeature):
                if not (java_predicate(self, "isOpenGL")):
                    self.setOpenGL(True)
                    modified = True
            else:
                if java_predicate(self, "isOpenGL"):
                    self.setOpenGL(False)
                    modified = True
        if gameFeature is openGLFeatureFactory.OPENGL_AND_GAME_HAVE_DIFFERENT_THREADS or gameFeature is openGLFeatureFactory.OPENGL_AS_GAME_THREAD:
            if features.isFeature(gameFeature):
                if gameFeature is not self.getType():
                    self.setType(gameFeature)
                    modified = True
        if gameFeature is openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444 or gameFeature is openGLFeatureFactory.IMAGE_COLOR_DEPTH_565 or gameFeature is openGLFeatureFactory.IMAGE_COLOR_DEPTH_8888:
            if features.isFeature(gameFeature):
                if self.getImageColor() is not gameFeature:
                    self.setImageColor(gameFeature)
                    if colorLocked:
                        if gameFeature is openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444:
                            self.setColor(openGLFeatureFactory.OPENGL_COLOR_DEPTH_4444)
                        elif gameFeature is openGLFeatureFactory.IMAGE_COLOR_DEPTH_565:
                            self.setColor(openGLFeatureFactory.OPENGL_COLOR_DEPTH_565)
                        elif gameFeature is openGLFeatureFactory.IMAGE_COLOR_DEPTH_8888:
                            self.setColor(openGLFeatureFactory.OPENGL_COLOR_DEPTH_8888)
                    modified = True
        if gameFeature is openGLFeatureFactory.OPENGL_COLOR_DEPTH_4444 or gameFeature is openGLFeatureFactory.OPENGL_COLOR_DEPTH_565 or gameFeature is openGLFeatureFactory.OPENGL_COLOR_DEPTH_8888:
            if features.isFeature(gameFeature):
                if self.getColor() is not gameFeature:
                    self.setColor(gameFeature)
                    modified = True
        if gameFeature is openGLFeatureFactory.OPENGL_AUTO_SELECT or gameFeature is openGLFeatureFactory.OPENGL_MINIMUM:
            if features.isFeature(gameFeature):
                self.setVersionSelector(gameFeature)
            modified = True
    

    @java_hints(opengl="bool")
    def setOpenGL(self, opengl):
        self.opengl = opengl
    

    def isOpenGL(self):
        return self.opengl
    

    @java_hints(imageColor="OpenGLFeature")
    def setImageColor(self, imageColor):
        self.imageColor = imageColor
    

    def getImageColor(self):
        return self.imageColor
    

    @java_hints(color="OpenGLFeature")
    def setColor(self, color):
        self.color = color
    

    def getColor(self):
        return self.color
    

    @java_hints(versionSelector="OpenGLFeature")
    def setVersionSelector(self, versionSelector):
        self.versionSelector = versionSelector
    

    def getVersionSelector(self):
        return self.versionSelector
    

    @java_hints(type_="OpenGLFeature")
    def setType(self, type_):
        self.type_ = type_
    

    def getType(self):
        return self.type_
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringBuffer = StringMaker()
        stringUtil = StringUtil.getInstance()
        stringBuffer.append(" isOpenGL: ")
        stringBuffer.appendboolean(java_predicate(self, "isOpenGL"))
        stringBuffer.append(" VersionSelector: ")
        stringBuffer.append(stringUtil.toString(self.getVersionSelector()))
        stringBuffer.append(" Type: ")
        stringBuffer.append(stringUtil.toString(self.getType()))
        stringBuffer.append(" Image Color: ")
        stringBuffer.append(stringUtil.toString(self.getImageColor()))
        stringBuffer.append(" Color: ")
        stringBuffer.append(stringUtil.toString(self.getColor()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.game.configuration.feature.Feature import Feature
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory


def _OpenGLConfiguration_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(OpenGLConfiguration, "instance", _OpenGLConfiguration_instance)

