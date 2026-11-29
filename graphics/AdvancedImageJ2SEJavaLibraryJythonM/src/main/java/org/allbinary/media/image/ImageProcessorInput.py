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
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals



class ImageProcessorInput(object):

    def _init_fields(self):
        if "bufferedImageArray" not in vars(self): self.bufferedImageArray = None
        if "files" not in vars(self): self.files = None
    

    def __init__(self, files, bufferedImageArray):
        from ab.java.io.File import File
        super(ImageProcessorInput, self).__init__()
        ImageProcessorInput._init_fields(self)
        self.bufferedImageArray = bufferedImageArray
        self.files = files
    

    def getBufferedImageArray(self):
        return self.bufferedImageArray
    

    def getFiles(self):
        from ab.java.io.File import File
        return self.files
# from java.awt.image.BufferedImage import BufferedImage
# from java.io.File import File


