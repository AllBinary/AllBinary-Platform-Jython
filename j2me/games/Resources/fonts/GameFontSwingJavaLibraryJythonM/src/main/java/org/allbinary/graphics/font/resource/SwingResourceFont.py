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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


# Draws the text of a Swing program with a font file from the resources of the program. 
class SwingResourceFont(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.INSTALL = "install"
    

    @staticmethod
    def getInstance():
        return SwingResourceFont.instance
    

    def __init__(self):
        SwingResourceFont._init_fields(self)
    

    @java_hints(name="str", resource="str")
    def install(self, name, resource):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.microemu.device.DeviceFactory import DeviceFactory
        from ab.org.microemu.device.j2se.J2SEFontManager import J2SEFontManager
        try:
            inputStream = ResourceUtil.getInstance().getResourceAsStream(resource)
            font = None
            try:
                font = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_awt_font"]).java_awt_font(Font.TRUETYPE_FONT, inputStream)
            finally:
                inputStream.close()
            GraphicsEnvironment.getLocalGraphicsEnvironment().registerFont(font)
            J2SEFontManager.setFaceName(name)
            (DeviceFactory.getDevice().getFontManager()).init()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(CommonStrings.getInstance().EXCEPTION, self, self.INSTALL, e)
# from java.awt.Font import Font
# from java.awt.GraphicsEnvironment import GraphicsEnvironment
# from java.io.InputStream import InputStream
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.microemu.device.DeviceFactory import DeviceFactory
# from org.microemu.device.j2se.J2SEFontManager import J2SEFontManager


def _SwingResourceFont_instance():
    return SwingResourceFont()

lazy_static(SwingResourceFont, "instance", _SwingResourceFont_instance)
