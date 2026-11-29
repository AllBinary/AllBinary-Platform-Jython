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
# package org.allbinary.logic.visual.media

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class MediaDataFactory(object):
    instance = None

    def _init_fields(self):
        self.AVI = MediaData("avi")
        self.BMP = MediaData("bmp")
        self.CEL = MediaData("cel")
        self.FITS = MediaData("fits")
        self.FLI = MediaData("fli")
        self.GBR = MediaData("gbr")
        self.GIF = MediaData("gif")
        self.GIH = MediaData("gih")
        self.JPG = MediaData("jpg")
        self.PIX = MediaData("pix")
        self.PNG = MediaData("png")
        self.PNM = MediaData("pnm")
        self.PSD = MediaData("psd")
        self.PSP = MediaData("psp")
        self.PS = MediaData("ps")
        self.SGI = MediaData("SGI")
        self.SWF = MediaData("swf")
        self.TGA = MediaData("tga")
        self.TIFF = MediaData("tiff")
        self.WMF = MediaData("wmf")

    def __init__(self):
        MediaDataFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return MediaDataFactory.instance
from ab.org.allbinary.logic.visual.media.MediaData import MediaData


def _MediaDataFactory_instance():
    return MediaDataFactory()

lazy_static(MediaDataFactory, "instance", _MediaDataFactory_instance)

