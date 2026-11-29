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
# package org.allbinary.input.automation.module.generic

from __future__ import absolute_import, division, print_function, unicode_literals



class GenericProfileCaptureWorkerFactory(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def getInstance(genericProfile):
        from ab.org.allbinary.input.automation.module.generic.SavedCaptureImagesWorker import SavedCaptureImagesWorker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerType import GenericProfileDataWorkerType
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.SavedCaptureGenericProfileDataWorkerType import SavedCaptureGenericProfileDataWorkerType
        from ab.org.allbinary.input.media.image.capture.CaptureWorkerInterface import CaptureWorkerInterface
        from ab.org.allbinary.input.media.image.capture.ScreenCaptureImagesWorker import ScreenCaptureImagesWorker
        vector = genericProfile.getGenericProfileDataWorkerTypeVector()
        size = vector.size()
        for index in range(0, size):
            genericProfileDataWorkerType = vector.get(index)
            if genericProfileDataWorkerType == GenericProfileDataWorkerType.SCREEN_CAPTURE:
                return ScreenCaptureImagesWorker()
            elif genericProfileDataWorkerType == GenericProfileDataWorkerType.SAVED_CAPTURE:
                return SavedCaptureImagesWorker(genericProfileDataWorkerType)
        raise Exception("No CaptureWorkerInterface specified in GenericProfile")
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
# from org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerType import GenericProfileDataWorkerType
# from org.allbinary.input.automation.module.generic.configuration.profile.SavedCaptureGenericProfileDataWorkerType import SavedCaptureGenericProfileDataWorkerType
# from org.allbinary.input.media.image.capture.CaptureWorkerInterface import CaptureWorkerInterface
# from org.allbinary.input.media.image.capture.ScreenCaptureImagesWorker import ScreenCaptureImagesWorker


