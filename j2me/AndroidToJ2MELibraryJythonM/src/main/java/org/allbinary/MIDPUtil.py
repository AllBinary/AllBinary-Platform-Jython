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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


#like microemu-playn, so the languages without overloading can be generated. The J2ME version uses the MIDP overloads.
class MIDPUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return MIDPUtil.instance
    

    @java_hints(width="int", height="int")
    def createImageWH(self, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageWH(width, height)
    

    @java_hints(imageData="list[int]", imageOffset="int", imageLength="int")
    def createImageFromByteArray(self, imageData, imageOffset, imageLength):
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageFromByteArray(imageData, imageOffset, imageLength)
    

    # throws IOException
    @java_hints(inputStream="InputStream")
    def createImageFromInputStream(self, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageFromInputStream(inputStream)
    

    # throws IOException, MediaException
    @java_hints(inputStream="InputStream", type_="str")
    def createPlayerFromInputStream(self, inputStream, type_):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.media.Manager import Manager
        from ab.javax.microedition.media.MediaException import MediaException
        from ab.javax.microedition.media.Player import Player
        return Manager.createPlayerFromInputStream(inputStream, type_)
    

    @java_hints(form="CommandForm", item="Item")
    def appendItem(self, form, item):
        from ab.javax.microedition.lcdui.Item import Item
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        return form.appendItem(item)
# from java.io.IOException import IOException
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.Item import Item
# from javax.microedition.media.Manager import Manager
# from javax.microedition.media.MediaException import MediaException
# from javax.microedition.media.Player import Player
# from org.allbinary.graphics.displayable.screen.CommandForm import CommandForm


def _MIDPUtil_instance():
    return MIDPUtil()

lazy_static(MIDPUtil, "instance", _MIDPUtil_instance)

