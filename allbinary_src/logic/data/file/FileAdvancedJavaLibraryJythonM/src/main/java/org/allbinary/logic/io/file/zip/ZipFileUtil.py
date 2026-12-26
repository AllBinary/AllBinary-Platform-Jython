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
# package org.allbinary.logic.io.file.zip

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ZipFileUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        ZipFileUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ZipFileUtil.instance
    

    @java_hints(outFilename="str", fileBasicArrayList="BasicArrayList")
    def create(self, outFilename, fileBasicArrayList):
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            zipFile = AbFile.createAbFile(outFilename)
            if zipFile.exists():
                zipFile.delete()
            zipFile.createNewFile()
            outputStream = ZipOutputStream(AbFileOutputStream.createFromAbFile(zipFile))
            streamUtil = StreamUtil.getInstance()
            stringBuffer = StringMaker()
            byteArray = [0] * (16384)
            fileInputStream = None
            size = fileBasicArrayList.size()
            current = 0
            for i in range(0, size):
                file = fileBasicArrayList.get(i)
                if java_predicate(file, "isDirectory"):
                    pass
                elif java_predicate(file, "isFile"):
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.appendint(current)
                    stringBuffer.append(" Creating Zip File Entry: ")
                    stringBuffer.append(file.getPath())
                    self.logUtil.putF(unicode(stringBuffer), self, "create()")
                    try:
                        fileInputStream = AbFileInputStream.createFromAbFile(file)
                        outputStream.putNextEntry(ZipEntry(file.getPath()))
                        streamUtil.get(fileInputStream, outputStream, byteArray)
                        outputStream.closeEntry()
                        streamUtil.close(fileInputStream)
                    except Exception as e:
                        self.logUtil.putF("Skipping File (Probably Local): " + (_js if [_js for _js in (file.getPath(),)][0] is not None else "null"), self, "create()")
                current = current + 1 if current != 2147483647 else -2147483648
            streamUtil.close(outputStream)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "create", e)
    

    # throws Exception
    @java_hints(path="str", zipFile="AbFile", fileName="str")
    def unzip(self, path, zipFile, fileName):
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        from ab.org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        buffer = [0] * (16384)
        inputStream = None
        try:
            inputStream = ZipInputStream(AbFileInputStream.createFromAbFile(zipFile))
            zipEntry = None
            stringBuffer = StringMaker()
            fileUtil = FileUtil.getInstance()
            while ([zipEntry for zipEntry in (inputStream.getNextEntry(),)][0]) is not None:
                entryName = zipEntry.getName()
                if java_predicate(zipEntry, "isDirectory"):
                    pass
                else:
                    entryFile = AbFile.createAbFile((path if path is not None else "null") + (entryName if entryName is not None else "null"))
                    stringBuffer.delete(0, stringBuffer.length())
                    stringBuffer.append("ZipEntry Name: ")
                    stringBuffer.append(entryName)
                    stringBuffer.append(" isFile: ")
                    stringBuffer.appendboolean(java_predicate(entryFile, "isFile"))
                    stringBuffer.append(" isDirectory: ")
                    stringBuffer.appendboolean(java_predicate(entryFile, "isDirectory"))
                    stringBuffer.append(" getParent: ")
                    stringBuffer.append(entryFile.getParent())
                    self.logUtil.putF(unicode(stringBuffer), self, "unzip")
                    dataOutputStream = DataOutputStreamFactory.getInstance().getInstanceForAbFile(entryFile)
                    fileUtil.write(inputStream, dataOutputStream, buffer)
                inputStream.closeEntry()
        finally:
            StreamUtil.getInstance().close(inputStream)
# from java.util.zip.ZipEntry import ZipEntry
# from java.util.zip.ZipInputStream import ZipInputStream
# from java.util.zip.ZipOutputStream import ZipOutputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
# from org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
# from org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
# from org.allbinary.logic.io.DataOutputStreamFactory import DataOutputStreamFactory
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


def _ZipFileUtil_instance():
    return ZipFileUtil()

lazy_static(ZipFileUtil, "instance", _ZipFileUtil_instance)

