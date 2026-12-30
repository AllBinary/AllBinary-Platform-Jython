# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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
# package org.allbinary.graphics.font.resource

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import os
import platform
from ab.java.lang.JavaRuntimeStatic import lazy_static


# Draws the text of an SWT program without OpenGL with a font file from the resources of the program. 
class SwtResourceFont(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.INSTALL = "install"
    

    @staticmethod
    def getInstance():
        return SwtResourceFont.instance
    

    def __init__(self):
        SwtResourceFont._init_fields(self)
    

    @java_hints(name="str", resource="str")
    def install(self, name, resource):
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.eclipse.swt.widgets.Display import Display
        from ab.org.microemu.app.ui.swt.SwtDeviceComponent import SwtDeviceComponent
        from ab.org.microemu.device.DeviceFactory import DeviceFactory
        from ab.org.microemu.device.swt.SwtFontManager import SwtFontManager
        try:
            path = self.getFile(resource).getPath()
            loaded = [False]
            _java_listener_owner = self
            class _JavaListenerN66268(object):
            
                

                def run(self):
                    from ab.org.eclipse.swt.widgets.Display import Display
                    loaded[0] = Display.getCurrent().loadFont(path)
            SwtDeviceComponent.syncExec(_JavaListenerN66268()
            )
            if not (loaded[0]):
                raise Exception(path)
            SwtFontManager.setFaceName(name)
            MyFontProcessor.getInstance().setFontLoaded(True)
            (DeviceFactory.getDevice().getFontManager()).init()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(CommonStrings.getInstance().EXCEPTION, self, self.INSTALL, e)
    

    # throws Exception
    @java_hints(resource="str")
    def getFile(self, resource):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.File import File
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        outputStream = ByteArrayOutputStream()
        inputStream = ResourceUtil.getInstance().getResourceAsStream(resource)
        try:
            buffer = [0] * (8192)
            size = inputStream.read(buffer)
            while size > 0:
                outputStream.write(buffer, 0, size)
                size = inputStream.read(buffer)
        finally:
            inputStream.close()
        fontAsBytes = outputStream.toByteArray()
        file = File(System.getProperty("java.io.tmpdir"), "allbinary_" + (_js if [_js for _js in (java_substring(resource, 1),)][0] is not None else "null") + ".ttf")
        if file.length() != len(fontAsBytes):
            fileOutputStream = FileOutputStream(file)
            try:
                fileOutputStream.write(fontAsBytes)
            finally:
                fileOutputStream.close()
        return file
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.File import File
# from java.io.FileOutputStream import FileOutputStream
# from java.io.InputStream import InputStream
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.eclipse.swt.widgets.Display import Display
# from org.microemu.app.ui.swt.SwtDeviceComponent import SwtDeviceComponent
# from org.microemu.device.DeviceFactory import DeviceFactory
# from org.microemu.device.swt.SwtFontManager import SwtFontManager


def _SwtResourceFont_instance():
    return SwtResourceFont()

lazy_static(SwtResourceFont, "instance", _SwtResourceFont_instance)

