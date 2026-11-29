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



class AllBinaryAndroidGameInitializationUtil(object):
    

    @staticmethod
    def init():
        from ab.org.allbinary.AndroidResources import AndroidResources
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.logic.system.security.licensing.PartnerIdentifierFileUtil import PartnerIdentifierFileUtil
        resourceUtil = ResourceUtil.getInstance()
        androidResources = AndroidResources.getInstance()
        licenseInitInfoUtil = LicenseInitInfoUtil.getInstance()
        resourceUtil.addResource(licenseInitInfoUtil.INITFILENAME, unicode(androidResources.raw.licenseinitdata))
        resourceUtil.addResource(PartnerIdentifierFileUtil.getInstance().FILE_NAME, unicode(androidResources.raw.partner))
        resourceUtil.addResource(licenseInitInfoUtil.ABOUT, unicode(androidResources.raw.about))
# from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.system.security.licensing.PartnerIdentifierFileUtil import PartnerIdentifierFileUtil


