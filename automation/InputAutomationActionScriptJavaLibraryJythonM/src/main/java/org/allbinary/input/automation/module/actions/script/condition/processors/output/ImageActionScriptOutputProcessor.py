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
# package org.allbinary.input.automation.module.actions.script.condition.processors.output

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class ImageActionScriptOutputProcessor(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    def __init__(self):
        ImageActionScriptOutputProcessor._init_fields(self)
    

    # throws Exception
    @staticmethod
    @java_hints(imageActionScriptOutputInterface="ImageActionScriptOutputInterface", frame="int")
    def process(imageActionScriptOutputInterface, frame):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.media.image.InputImageIOInterfaceFactory import InputImageIOInterfaceFactory
        from ab.org.allbinary.input.media.image.InputImageType import InputImageType
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.io.ImageIOInterface import ImageIOInterface
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        logUtil.putF("Start - Processing at: " + (_js if [_js for _js in (unicode(imageActionScriptOutputInterface),)][0] is not None else "null"), "ImageActionScriptOutputProcessor", commonStrings.PROCESS)
        imageTypes = imageActionScriptOutputInterface.getImageTypes()
        vector = imageTypes.getVector()
        size = vector.size()
        for index in range(0, size):
            imageType = vector.get(index)
            imageIOInterface = InputImageIOInterfaceFactory.getInstance(imageType)
            imageIOInterface.save(frame)
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.input.media.image.InputImageIOInterfaceFactory import InputImageIOInterfaceFactory
# from org.allbinary.input.media.image.InputImageType import InputImageType
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.image.io.ImageIOInterface import ImageIOInterface
# from org.allbinary.string.CommonStrings import CommonStrings


