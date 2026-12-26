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
# package org.allbinary.logic.system.security.licensing

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class LicenseServerInitFileUtil(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.SimpleFileUtil import SimpleFileUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.NULL_OUTPUT_STREAM = SimpleFileUtil.nullOutputStream()

    def __init__(self):
        LicenseServerInitFileUtil._init_fields(self)
    

    def init(self):
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.logic.io.file.FileFactory import FileFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        try:
            filePath = LicenseInitInfoUtil.getInstance().INITFILENAME
            LicenseInitInfoUtil.getInstance().setFilePath(StringUtil.getInstance().EMPTY_STRING)
            if FileFactory.getInstance().isFile(filePath):
                self.logUtil.putF("Using Existing License File", self, self.commonStrings.INIT)
            else:
                self.write()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
    

    def write(self):
        from ab.java.io.InputStream import InputStream
        from ab.java.io.OutputStream import OutputStream
        from ab.org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        fileOutputStream = self.NULL_OUTPUT_STREAM
        try:
            resourceUtil = ResourceUtil.getInstance()
            filePath = LicenseInitInfoUtil.getInstance().INITFILENAME
            inputStream = resourceUtil.getResourceAsStream(filePath)
            self.logUtil.putF("Writing Default License File", self, self.commonStrings.INIT)
            fileStreamFactory = FileStreamFactory.getInstance()
            fileOutputStream = fileStreamFactory.getFileOutputStreamInstance(StringUtil.getInstance().EMPTY_STRING, filePath)
            b = 0
            index = 0
            while True:
                b = inputStream.read()
                if b == -1:
                    break
                (getattr(fileOutputStream, "write_j1_1", fileOutputStream.write) if type(fileOutputStream).__name__ == "OutputStream" else fileOutputStream.write)(b)
                index = index + 1 if index != 2147483647 else -2147483648
            self.logUtil.putF("Wrote Bytes: " + unicode(index), self, self.commonStrings.INIT)
            fileOutputStream.flush()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
        finally:
            StreamUtil.getInstance().close(fileOutputStream)
# from java.io.InputStream import InputStream
# from java.io.OutputStream import OutputStream
# from org.allbinary.business.init.LicenseInitInfoUtil import LicenseInitInfoUtil
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.FileFactory import FileFactory
# from org.allbinary.logic.io.file.SimpleFileUtil import SimpleFileUtil
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


