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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageTypeUtil(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.PNG = "png"
        self.JPG = "jpg"
        self.GIF = "gif"
        self.list_ = BasicArrayListD()
    

    def __init__(self):
        ImageTypeUtil._init_fields(self)
        self.list_.add(self.JPG)
        self.list_.add(self.GIF)
        self.list_.add(self.PNG)
    

    def isSupported(self, mediaFileType):
        mediaFileType = mediaFileType.lower()
        for index in range(self.list_.size() - 1, 0 - 1, -1):
            name = self.list_.get(index)
            if ((mediaFileType > name) - (mediaFileType < name)) == 0:
                return True
        return False
    

    @staticmethod
    def getInstance():
        return ImageTypeUtil.SINGLETON
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _ImageTypeUtil_SINGLETON():
    return ImageTypeUtil()

lazy_static(ImageTypeUtil, "SINGLETON", _ImageTypeUtil_SINGLETON)

