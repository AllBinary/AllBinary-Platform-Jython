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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


#like microemu-playn, so the languages without overloading can be generated. J2ME uses the MIDP overloads.
class MIDPUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return MIDPUtil.instance
    

    def createImageWH(self, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageWH(width, height)
    

    def createImageFromByteArray(self, imageData, imageOffset, imageLength):
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageFromByteArray(imageData, imageOffset, imageLength)
    

    # throws IOException
    def createImageFromInputStream(self, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageFromInputStream(inputStream)
    

    # throws IOException, MediaException
    def createPlayerFromInputStream(self, inputStream, type_):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.media.Manager import Manager
        from ab.javax.microedition.media.MediaException import MediaException
        from ab.javax.microedition.media.Player import Player
        return Manager.createPlayerFromInputStream(inputStream, type_)
    

    def appendItem(self, form, item):
        from ab.javax.microedition.lcdui.Form import Form
        from ab.javax.microedition.lcdui.Item import Item
        return form.appendItem(item)
# from java.io.IOException import IOException
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Form import Form
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.Item import Item
# from javax.microedition.media.Manager import Manager
# from javax.microedition.media.MediaException import MediaException
# from javax.microedition.media.Player import Player


def _MIDPUtil_instance():
    return MIDPUtil()

lazy_static(MIDPUtil, "instance", _MIDPUtil_instance)

