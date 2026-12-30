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
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.FILE = "OpenGLConfiguration.dat"
        self.commonStrings = CommonStrings.getInstance()
        self.tsUtil = TsUtil.getInstance()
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
        from ab.org.allbinary.logic.io.file.FileFactory import FileFactory
        OpenGLConfiguration._init_fields(self)
        try:
            if FileFactory.getInstance().isFile(self.FILE):
                self.read()
            else:
                self.write()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
    

    # throws Exception
    def read(self):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.java.io.DataInputStream import DataInputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
        fileInputStreamFactory = FileStreamFactory.getInstance()
        fileInputStream = fileInputStreamFactory.getFileInputStreamInstance(StringUtil.getInstance().EMPTY_STRING, self.FILE)
        dataInputStream = DataInputStream(fileInputStream)
        openGLValue = dataInputStream.readInt()
        if openGLValue == 0:
            self.setOpenGL(False)
        elif openGLValue == 1:
            self.setOpenGL(True)
        else:
            raise Exception("Invalid OpenGL Setting")
        version = dataInputStream.readUTF()
        if ((version > openGLFeatureFactory.OPENGL_AUTO_SELECT.getName()) - (version < openGLFeatureFactory.OPENGL_AUTO_SELECT.getName())) == 0:
            self.setVersionSelector(openGLFeatureFactory.OPENGL_AUTO_SELECT)
        elif ((version > openGLFeatureFactory.OPENGL_MINIMUM.getName()) - (version < openGLFeatureFactory.OPENGL_MINIMUM.getName())) == 0:
            self.setVersionSelector(openGLFeatureFactory.OPENGL_MINIMUM)
        else:
            raise Exception("OpenGLConfiguration: Error reading version selector: " + (version if version is not None else "null"))
        type_ = dataInputStream.readUTF()
        if ((type_ > openGLFeatureFactory.OPENGL_AS_GAME_THREAD.getName()) - (type_ < openGLFeatureFactory.OPENGL_AS_GAME_THREAD.getName())) == 0:
            self.setType(openGLFeatureFactory.OPENGL_AS_GAME_THREAD)
        elif ((type_ > openGLFeatureFactory.OPENGL_AND_GAME_HAVE_DIFFERENT_THREADS.getName()) - (type_ < openGLFeatureFactory.OPENGL_AND_GAME_HAVE_DIFFERENT_THREADS.getName())) == 0:
            self.setType(openGLFeatureFactory.OPENGL_AND_GAME_HAVE_DIFFERENT_THREADS)
        else:
            raise Exception("OpenGLConfiguration: Error reading image color")
        imageColor = dataInputStream.readUTF()
        if ((imageColor > openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444.getName()) - (imageColor < openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444.getName())) == 0:
            self.setImageColor(openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444)
        elif ((imageColor > openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444.getName()) - (imageColor < openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444.getName())) == 0:
            self.setImageColor(openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444)
        elif ((imageColor > openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444.getName()) - (imageColor < openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444.getName())) == 0:
            self.setImageColor(openGLFeatureFactory.IMAGE_COLOR_DEPTH_4444)
        else:
            raise Exception("OpenGLConfiguration: Error reading image color: " + (imageColor if imageColor is not None else "null"))
        color = dataInputStream.readUTF()
        if ((color > openGLFeatureFactory.OPENGL_COLOR_DEPTH_4444.getName()) - (color < openGLFeatureFactory.OPENGL_COLOR_DEPTH_4444.getName())) == 0:
            self.setColor(openGLFeatureFactory.OPENGL_COLOR_DEPTH_4444)
        elif ((color > openGLFeatureFactory.OPENGL_COLOR_DEPTH_565.getName()) - (color < openGLFeatureFactory.OPENGL_COLOR_DEPTH_565.getName())) == 0:
            self.setColor(openGLFeatureFactory.OPENGL_COLOR_DEPTH_565)
        elif ((color > openGLFeatureFactory.OPENGL_COLOR_DEPTH_8888.getName()) - (color < openGLFeatureFactory.OPENGL_COLOR_DEPTH_8888.getName())) == 0:
            self.setColor(openGLFeatureFactory.OPENGL_COLOR_DEPTH_8888)
        else:
            raise Exception("OpenGLConfiguration: Error reading color: " + (color if color is not None else "null"))
        PreLogUtil.put("Read Configuration: " + (_js if [_js for _js in (unicode(self),)][0] is not None else "null"), self, "read")
    

    # throws Exception
    def write(self):
        from ab.java.io.Closeable import Closeable
        from ab.java.io.OutputStream import OutputStream
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.io.NullCloseable import NullCloseable
        closeable = NullCloseable.NULL_CLOSEABLE
        try:
            PreLogUtil.put("Write Configuration: " + (_js if [_js for _js in (unicode(self),)][0] is not None else "null"), self, "write")
            fileInputStreamFactory = FileStreamFactory.getInstance()
            fileOutputStream = fileInputStreamFactory.getFileOutputStreamInstance(StringUtil.getInstance().EMPTY_STRING, self.FILE)
            dataOutputStream = AbDataOutputStream(fileOutputStream)
            closeable = dataOutputStream
            if java_predicate(self, "isOpenGL"):
                dataOutputStream.writeInt(1)
            else:
                dataOutputStream.writeInt(0)
            dataOutputStream.writeUTF(self.getVersionSelector().getName())
            dataOutputStream.writeUTF(self.getType().getName())
            dataOutputStream.writeUTF(self.getImageColor().getName())
            dataOutputStream.writeUTF(self.getColor().getName())
            dataOutputStream.flush()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            StreamUtil.getInstance().close(closeable)
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        features = Features.getInstance()
        if ChangedGameFeatureListener.getInstance().isChangedFeature(MainFeatureFactory.getInstance().STATIC):
            openGLFeatureFactory = OpenGLFeatureFactory.getInstance()
            if java_predicate(self, "isOpenGL"):
                if features.isFeature(openGLFeatureFactory.OPENGL_2D) or features.isFeature(openGLFeatureFactory.OPENGL_3D) or features.isFeature(openGLFeatureFactory.OPENGL_2D_AND_3D):
                    if not (features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)):
                        self.logUtil.putF("Turning on OpenGL as Default", self, self.commonStrings.INIT)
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
                    self.logUtil.putF("OpenGL is enabled, but this game does not support OpenGL (Probably from installing with the same package name from a game that had OpenGL available)", self, self.commonStrings.INIT)
            else:
                self.logUtil.putF("OpenGL is Off", self, self.commonStrings.INIT)
        else:
            if java_predicate(self, "isOpenGL") and not (features.isDefault(OpenGLFeatureFactory.getInstance().OPENGL)):
                PreLogUtil.put("OpenGL is set but not Enabled since statics where not cleared (Reboot or Complete exit is Required)", self, self.commonStrings.INIT)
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
        if modified:
            self.write()
    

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
# from java.io.Closeable import Closeable
# from java.io.DataInputStream import DataInputStream
# from java.io.InputStream import InputStream
# from java.io.OutputStream import OutputStream
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.FileFactory import FileFactory
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.game.configuration.feature.Feature import Feature
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.io.NullCloseable import NullCloseable
from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory


def _OpenGLConfiguration_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(OpenGLConfiguration, "instance", _OpenGLConfiguration_instance)

