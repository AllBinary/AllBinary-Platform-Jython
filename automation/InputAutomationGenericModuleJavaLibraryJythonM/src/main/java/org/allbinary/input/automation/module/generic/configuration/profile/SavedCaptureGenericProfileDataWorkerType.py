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
# package org.allbinary.input.automation.module.generic.configuration.profile

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerType import GenericProfileDataWorkerType


@java_inherited_overloads
class SavedCaptureGenericProfileDataWorkerType(GenericProfileDataWorkerType):
    SAVED_CAPTURE = None
    def _java_defaults(self):
        vars(self).setdefault("path", None)
        vars(self).setdefault("lastFrame", 0)

    def _init_fields(self):
        if "path" not in vars(self): self.path = None
        if "lastFrame" not in vars(self): self.lastFrame = 0
    

    @java_hints(name="str", path="str", lastFrame="int")
    def __init__(self, name, path, lastFrame):
        SavedCaptureGenericProfileDataWorkerType._java_defaults(self)
        super(SavedCaptureGenericProfileDataWorkerType, self).__init__(name)
        SavedCaptureGenericProfileDataWorkerType._init_fields(self)
        self.setPath(path)
        self.setLastFrame(lastFrame)
    

    def getPath(self):
        return self.path
    

    @java_hints(path="str")
    def setPath(self, path):
        self.path = path
    

    def getLastFrame(self):
        return self.lastFrame
    

    @java_hints(lastFrame="int")
    def setLastFrame(self, lastFrame):
        self.lastFrame = lastFrame
# from org.allbinary.input.media.image.InputImageType import InputImageType


def _SavedCaptureGenericProfileDataWorkerType_SAVED_CAPTURE():
    from ab.org.allbinary.input.media.image.InputImageType import InputImageType
    return SavedCaptureGenericProfileDataWorkerType("Saved " + java_str(InputImageType.CAPTURE.getName()), "c:\\share\\captures\\2\\", 100)

lazy_static(SavedCaptureGenericProfileDataWorkerType, "SAVED_CAPTURE", _SavedCaptureGenericProfileDataWorkerType_SAVED_CAPTURE)

