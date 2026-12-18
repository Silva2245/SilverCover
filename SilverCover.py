import os
import sys
from Crypto.Cipher import AES
import rsa
from colorama import *
from argparse import *
from hashlib import *
from random import *
from base64 import *
from PyPDF2 import *
from PIL import *

class Loader:
    def __init__(self):
        self.n = None

    def Load(self, FileName : str) -> bytes:
        try:
            f = open(FileName, 'rb')
            d = f.read()
            f.close()
            if Verbose == True:
                print(Cyan + f'File {FileName} Loaded..' + Reset)
            return d
        except Exception as e:
            print(Red + f'Error Happened in Loader.Load() : {str(e)}')
            sys.exit(0)

    def SaveFile(self, FileName : str, FileData : bytes):
        try:
            f = open(FileName, 'wb')
            f.write(FileData)
            f.close()
            if Verbose == True:
                print(Cyan + f'File {FileName} Saved..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Loader.SaveFile() : {str(e)}' + Reset)
            sys.exit(0)

class KeyGenerator:
    def __init__(self):
        self.al : list[str] = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
                   'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
                    'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
                    'u', 'v', 'w', 'x', 'y', 'z',
                    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
                    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
                    'U', 'V', 'W', 'X', 'Y', 'Z',
                    '!', '@', '#', '$', '^', '&', '*', '(', ')',
                    '-', '_', '=', '+', '[', ']', '{', '}', '|', ';',
                    ':', '"', '<', '>', ',', '.', '?', '/', '`', '~']

    def GenerateRandomMinorKey(self) -> str:
        try:
            k : str = ''
            if Verbose == True:
                print(Cyan + 'Generating Random Minor Key..' + Reset)
            for x in range(12):
                c = choice(self.al)
                k = k+c
                if Verbose == True:
                    print(Magenta + f'Generated : {k}' + Reset)
            vm = self.ValidateMinorKey(k)
            if vm == True:
                return k
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMinorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomMajorKey(self) -> str:
        try:
            k : str = ''
            if Verbose == True:
                print(Cyan + 'Generating Random Major Key..' + Reset)
            for x in range(32):
                c = choice(self.al)
                k = k+c
                if Verbose == True:
                    print(Magenta + f'Generated : {k}' + Reset)
            vm = self.ValidateMajorKey(k)
            if vm == True:
                return k
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMajorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMinorKey(self, MinorKey : str) -> bytes:
        try:
            if len(MinorKey) == 12:
                if Verbose == True:
                    print(Cyan + f'Minor Key {MinorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Minor Key Length Must be equal to 12 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.ValidateMinorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMajorKey(self, MajorKey : str) -> bool:
        try:
            if len(MajorKey) == 32:
                if Verbose == True:
                    print(Cyan + f'Major Key {MajorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Major Key Length Must be equal to 32 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.ValidateMajorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomMinorKeyList(self, Count : int) -> list[str]:
        try:
            l : list[str] = []
            if Verbose == True:
                print(Cyan + 'Generating Random Minor Key List' + Reset)
            for x in range(Count):
                k = self.GenerateRandomMinorKey()
                l.append(k)
                if Verbose == True:
                    print(Cyan + f'Minor Key {k} Added To The List' + Reset)
            return l
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMinorKeyList() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomMajorKeyList(self, Count : int) -> list[str]:
        try:
            l : list[str] = []
            if Verbose == True:
                print(Cyan + 'Generating Random Major Key List' + Reset)
            for x in range(Count):
                k = self.GenerateRandomMajorKey()
                l.append(k)
                if Verbose == True:
                    print(Cyan + f'Major Key {k} Added To The List' + Reset)
            return l
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomMajorKeyList() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateSplitter(self, DigitCount : int) -> str:
        try:
            s : str = ''
            for x in range(DigitCount):
                c = choice(self.al)
                s = s+c
                if Verbose == True:
                    print(Cyan + f'Splitter : {s}' + Reset)
            return s          
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateSplitter() : {str(e)}' + Reset)
            sys.exit(0)

    def GenerateRandomSplitterList(self, Count : int, digitcount : int) -> list[str]:
        try:
            l : list[str] = []
            for x in range(Count):
                s : str = self.GenerateSplitter(digitcount)
                l.append(s)
                if Verbose == True:
                    print(Cyan + f'The Splitter {s} Was Added To The Splitter List' + Reset)
            return l
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomSplitterList() : {str(e)}' + Reset)
            sys.exit(0)
    
    def GenerateRandomRSAKeyList(self, Count : int) -> tuple:
        try:
            puks : list[rsa.PublicKey] = []
            pvks : list[rsa.PrivateKey] = []
            for x in range(Count):
                puk, pvk = rsa.newkeys(2048)
                puks.append(puk)
                if Verbose == True:
                    print(Cyan + str(puk) + Reset)
                    print(Cyan + 'Generated and Appended' + Reset)
                pvks.append(pvk)
                if Verbose == True:
                    print(Cyan + str(pvk) + Reset)
                    print(Cyan + 'Generated and Appended' + Reset)
            if Verbose == True:
                print(Cyan + 'RSA Key List Generated...' + Reset)
            res : tuple = (puks, pvks)
            return res
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.GenerateRandomRSAKeyList() : {str(e)}' + Reset)
            sys.exit(0)

class Injector:
    def __init__(self):
        self.l = Loader()
        self.SplitList : list[str] = ['/lC9wZxD`yTN"DYy@KxMBw*g??sN@KpmKEK_BC$|', '}?RJy3b{]>W-su+UfRga(Ce40TWqsu!.j.{5O(XE', 'kJPX`7bazV:>S.K1ggC:"T>>mg{fu(rR*VR_fXp~', 
                                      'l6{6?m#C;UOLcf[JsFUc3tOwN!b7R@sy^;Bp=hO9', 'e9#0LNR_6SK<0GeIl!1M*H_<R?-XL6X,5yC`;M25', 'R=htG2^XB;GP@hcM5<3UJ;<lQuG9+72]d7U/|qDf', 
                                      'r:+H0Q&X`Tj/O6m&2_~Cag]e:,QyDJhGm~[Bj"Oh', 'mhROUQ7UZVF;=[[&fgWJ3QnlGd#!Thmn!`,=qrno', 'w/=P#-qL4_EfhjIj,9_-!*:,u{a}&cyzsfB}VwBa', 
                                      'hy($VK&BjbD=,jQ$Q]*V+,?O,7[9TT`]U+yJW(Bd', '-YUqn6kRBvH$gM_-xoe>5>Th4wN.czg-p;,>P-w!', 'o}"Gc+{-SAhUQwkktU*$0"a&zSv?p[]?0Lo>d?MS', 
                                      'Dr{xwRs/>cOLQimVYG{jNfi"Q#}<mxXKt({USOHc', 'gk3D0Xp<+YwML|0i}qEyKfR$i+N;i|O/IUzejnR1', '*^|5LQWB#nd4qT)0Otv"S+Hw0bUyk;!v=zWf]*nL', 
                                      'R"Igk]yaq1G+)WRSc-Iq[O~c!:y]FEhW/s>8=<Ab', 'hdK~1kj!lnm:5BnBI9S;tjX:;3af})]xm!MoC^ZS', 'qs4LmK?!IE6UWPHU5L]-*^+pJ!1_XcWNKA>gIcDl', 
                                      'uIuYU6Ktp5ywEUigQvXX>*$uJbTD~bD*mg2h<_!3', '-`XpST*&ui~7+Ix]2VW^|p_.z}7L#z!#XN$CdF;,', ')zOq+7i)ZgupX[4p^a?"0&jn3!,>idAF*~/A|zE^', 
                                      '$G3:lj12ILgs&{T7NYl82lbMp>==DGqu,sAdSNHg', '{EJtq^+-zLBsW^p"4FOP6"-5?~ENfXorx<mO1s[.', 'qBYz/LiKUGA?x2&"mH~?j&5})jo+:6K!(oXBQg]T', 
                                      '@lZYY9XYZy=`+$}Yy4(axC?Q4YnCW4pdzK<H_d]Q', 'y,G;&9K]9l|xZtQ7wt&zPpT[D![uykBdY_8<>&?z', '=ti5,K/YF]t^nzX={~KT(B6G(:>ra*yq*EG`+.*v', 
                                      '}3a>X/BV25v1Cec8Rd;ek}(BI~8M|ZH";i,lZPY*', '[=]V<8wsFD="Tq1ySG.;CfA|6{FAh:N`nKQ5;w}i', 'g9}K4nXQ#V0FUv.5{xb}P*i1fXs5>|0"/{TJdr_l']
        self.Splitter : list[bytes] = [b64encode(str(x).encode('utf-8')) for x in self.SplitList]
        if Verbose == True:
            print(Cyan + 'Injector Splitter Initialized..' + Reset)

    def Steg(self, Data1 : bytes, Data2 : bytes, splitter : str) -> bytes:
        try:
            split : bytes = b64encode(splitter.encode('utf-8'))
            nd = Data1 + split + Data2
            if Verbose == True:
                print(Cyan + 'Data Injected Using Steg..' + Reset)
            return nd
        except Exception as e:
            print(Red + f'Error Happened in Injector.Steg() : {str(e)}' + Reset)
            sys.exit(0)

    def DeSteg(self, Data : bytes, splitter : str) -> tuple[bytes]:
        try:
            splitt : bytes = b64encode(splitter.encode('utf-8'))
            sd : tuple[bytes]= Data.split(splitt)
            if Verbose == True:
                print(Cyan + 'Data Extracted Using DeSteg..' + Reset)
            return sd
        except Exception as e:
            print(Red + f'Error Happened in Injector.DeSteg() : {str(e)}' + Reset)
            sys.exit(0)

    def DefSteg(self, Data1 : bytes, Data2 : bytes) -> bytes:
        try:
            split : str = choice(self.SplitList)
            if Verbose == True:
                print(Cyan + f'Splitter Chosen : {split}' + Reset)
            splitter : bytes = b64encode(split.encode('utf-8'))
            nd = Data1 + splitter + Data2
            if Verbose == True:
                print(Cyan + 'Data Injected Using Defualt Steg..' + Reset)
            return nd
        except Exception as e:
            print(Red + f'Error Happened in Injector.DefSteg() : {str(e)}' + Reset)
            sys.exit(0)

    def DefDeSteg(self, Data : bytes) -> tuple[bytes]:
        try:
            sd : tuple[bytes] = None
            for split in self.SplitList:
                if Verbose == True:
                    print(Cyan + f'Trying Splitter : {str(split)}' + Reset)
                splitter : bytes = b64encode(str(split).encode('utf-8'))
                try:
                    sd = Data.split(splitter)
                    if len(sd) != 2:
                        continue
                    if Verbose == True:
                        print(Cyan + f'Data Extracted Using Defualt DeSteg with Splitter : {str(split)}' + Reset)
                    break
                except Exception as e:
                    continue
            return sd
        except Exception as e:
            print(Red + f'Error Happened in Injector.DefDeSteg() : {str(e)}' + Reset)
            sys.exit(0)

    def StegFile(self, StegFileName : str, InjectFileName : str):
        try:
            StegFileData = self.l.Load(StegFileName)
            InjectFileData = self.l.Load(InjectFileName)
            FinalData : bytes = None
            if Splitter == 'def':
                FinalData = self.DefSteg(StegFileData, InjectFileData)
            else:
                FinalData = self.Steg(StegFileData, InjectFileData, Splitter)
            NewFileName = StegFileName + '.s' if OutputFileName in [None, 'None', ''] else OutputFileName
            self.l.SaveFile(NewFileName, FinalData)
            if Verbose == True:
                print(Cyan + f'File {InjectFileName} Injected into {StegFileName} and Saved as {NewFileName}..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Injector.StegFile() : {str(e)}' + Reset)
            sys.exit(0)

    def DeStegFile(self, DeStegFileName : str):
        try:
            StegFileData = self.l.Load(DeStegFileName)
            FileData : bytes = None
            StegData : bytes = None
            if Splitter == 'def':
                FileData, StegData = self.DefDeSteg(StegFileData)
            else:
                FileData, StegData = self.DeSteg(StegFileData, Splitter)
            NewFileName = DeStegFileName.replace('.s', '') if OutputFileName in [None, 'None', ''] else OutputFileName
            self.l.SaveFile(NewFileName, FileData)
            self.l.SaveFile('StegData', StegData)
            if Verbose == True:
                print(Cyan + f'File {DeStegFileName} DeStegged and Saved as {NewFileName} and StegData..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Injector.DeStegFile() : {str(e)}' + Reset)
            sys.exit(0)

    def StegPhoto(self, StegPhotoFileName : str, InjectData : bytes):
        try:
            pass
        except Exception as e:
            print(Red + f'Error Happened in Injector.StegPhoto() : {str(e)}' + Reset)
            sys.exit(0)

    def DeStegPhoto(self, DeStegPhotoFileName : str):
        try:
            pass
        except Exception as e:
            print(Red + f'Error Happened in Injector.DeStegPhoto() : {str(e)}' + Reset)
            sys.exit(0)

class Encryptor:
    def __init__(self):
        try:
            self.l = Loader()
            self.i = Injector()
            self.kg = KeyGenerator()
            self.defMnk : list[str] = ['AG/}<;802|?!', 'WkBMfX&&D*:[', '2u^{=,kCA"~,', '/D@0Ru4J{;^x', 'qp{-_5S2=*b3', '{mdNw+O8C$1v', 
                                        'GRkeg{of*3^N', '8j.@},kF8CK;', 'gKO)}&98K3fv', 'J/ixrCQlevU-', 'MV1Ic+f6#O/]', '8QDv4T.z,N"0', 
                                        'F5/23y_ZR#^)', 'Y@encZ`nQu!`', 'prNzuvo:I~W4', '=6NNl$!uZ_H(', '-^}&{)2VR3PA', 'E3N0xgi~}:TR', 
                                        '.8LAw`Eve0iQ', 'b8p[`2OR3FBH', ':ScEi0m$T-O6', 'olK7$$;lxnOT', 'HJueFp.d350p', ')AR:m{PK!yo_', 
                                        ']]&]9Kfw@S91', 'Ut7n:2#@}^~u', '(*,;sYdqwkDf', '0Us?Q-m7!]b`', '8_8FdZIF}fAB', 'E-asGy/LXo=p']
            self.defMjk : list[str] = ['::?j.w*5G>r&1TAUZ>:u1_1K01;l=)(S', '16"Ki/K5@?kXq(mG6>I$?mK=xQt#RVjm', '/&J|<GTGG_fs8o(Pmq6*mwma>7iGp_G`', 
                                       '"<Jkh}>ITL<>Yid!o9,=h~XvRPEYLe@F', 'lNK)9c<n8eU]+H]dpb84mIYZNpc}dYQi', '~A.BZsKJrRF=j5PCPbw4[4`PvG=Ol(kG', 
                                       '//ElC$C(kZ^kEVY0fIV/Q<e1d6a5g=H[', '8*PY}r.PM;6Y/I$jchdWjD&J*[am)!U@', '=PeEK1dLl#3]U1-S!6.T[eqr=Wj+I9P#', 
                                        'cPPMNC7dW.bWp$va*ZA:v6=ZINsXcH2|', '$wEe7Oc2`iZLa2;-KfC/VH_7=_|Nxir.', ']n-cr]jF|UcvB9i0"4dRa~B3t1f)P;OA', 
                                        'Q58w9e`PFNwniyS@4K^ohSa26Y:]zp$;', 'N]#q7S^N>K"!fh(qa)LZUoXt=>j6a6B2', '#K[UcaZ&c#_vLyw$VdWtG&!U)6L(WtI>', 
                                        'zDrhie)NmK&IeP#djwm{9hHG`zMXRdfZ', '[[f[HkdTlC}4!PHe![9u9F"UC;Lm1CAj', '>C-b+;JaIlaJWHKw,j{}D-lA;G:?GX7V', 
                                        'Q/<($5bxjzJ+BNTMb/b*dvjiw0-DW6VT', '90*K4nAAl;;/hiM=W?0iF><`t7y3WI+2', 'CpMs~]7CJa7}pO{=NQb/HLv1iS+hv/<R', 
                                        'YKBXQibAo9"qH*I8$=JHI[7sh!>;<N][', '@R$tqMKLH+Wv9_ccp&CjDM^Nvx+VI+sR', '"Yv*GAk2R~ocm(`^~54>PQzf;Fz{ZOS}', 
                                        ']p$7p^h)`.lB"zSBem`D}dMdfSEjHjLp', 'ZC#J-OtD9/KBRkKA}-<q0A)TpXZ$Q)h/', 'bd@Uy^[)C$mya0u9"<hZgr0?jzLfv*Y*', 
                                        'og(X>jn2aJ34Va&n+"#8+-Ox:Cu>a8vq', '_[5N!:<sca+2k2XQ?IHtqk"/*Zb@t0WS', 'rF!?)(h2Qn{XWOCq)Y;B8(Bc5y]DVA2_']
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.__init__() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMajorKey(self, MajorKey : str) -> bool:
        try:
            if len(MajorKey) == 32:
                if Verbose == True:
                    print(Cyan + f'Major Key {MajorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Major Key Length Must be equal to 32 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in KeyGenerator.ValidateMajorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def ValidateMinorKey(self, MinorKey : str) -> bool:
        try:
            if len(MinorKey) == 12:
                if Verbose == True:
                    print(Cyan + f'Minor Key {MinorKey} Validated..' + Reset)
                return True
            else:
                print(Grey + 'Minor Key Length Must be equal to 12 digits' + Reset)
                return False
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.ValidateMinorKey() : {str(e)}' + Reset)
            sys.exit(0)

    def AESEncrypt(self, Data : bytes, MajorKey : str, MinorKey : str) -> tuple[bytes]:
        try:
            mv : bool = True if self.ValidateMinorKey(MinorKey) == True and self.ValidateMajorKey(MajorKey) == True else False
            if mv == True:
                mnk = MinorKey.encode('utf-8')
                mjk = MajorKey.encode('utf-8')
                a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
                cipher, tag = a.encrypt_and_digest(Data)
                if Verbose == True:
                    print(Cyan + 'AES Data Encrypted..' + Reset)
                return (cipher, tag)
            else:
                sys.exit(0)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.AESEncrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def AESDecrypt(self, Data : bytes, Tag : bytes, MajorKey : str, MinorKey : str) -> bytes:
        try:
            mv : bool = True if self.ValidateMinorKey(MinorKey) == True and self.ValidateMajorKey(MajorKey) == True else False
            if mv == True:
                mnk = MinorKey.encode('utf-8')
                mjk = MajorKey.encode('utf-8')
                a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
                plain = a.decrypt_and_verify(Data, Tag)
                if Verbose == True:
                    print(Cyan + 'AES Data Decrypted..' + Reset)
                return plain
            else:
                sys.exit(0)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.AESDecrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def DefAESEncrypt(self, Data : bytes) -> tuple[bytes]:
        try:
            mnk : bytes = choice(self.defMnk).encode('utf-8')
            mjk : bytes = choice(self.defMjk).encode('utf-8')
            a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
            CipherData, Tag = a.encrypt_and_digest(Data)
            if Verbose == True:
                print(Green + f'Data Was Encrypted by Defualt Major Key {mjk.decode('utf-8')} and Default Minor Key {mnk.decode('utf-8')}' + Reset)
            return(CipherData, Tag)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DefAESEncrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def DefAESDecrypt(self, Data : bytes, Tag : bytes) -> bytes:
        try:
            for x in self.defMjk:
                for y in self.defMnk:
                    try:
                        if Verbose == True:
                            print(Cyan + f'Trying Major Key {x} and Minor Key {y}' + Reset)
                        mnk : bytes = y.encode('utf-8')
                        mjk : bytes = x.encode('utf-8')
                        a = AES.new(key=mjk, mode=AES.MODE_GCM, nonce=mnk)
                        plain = a.decrypt_and_verify(Data, Tag)
                        if Verbose == True:
                            print(Green + 'Data Decrypted Successfully..' + Reset)
                        return plain
                    except Exception as crypt:
                        continue
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DefAESDecrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def RSAEncrypt(self, Data : bytes) -> bytes:
        try:
            puk = rsa.PublicKey(20297768998920710948566957692911632459181885511139138802377399903332400110486012369702459168570678588699444962080509870646721226080363238185198146221155304361042885813184024656100646116965161860597941527466729184389920596184769813419436181167516470318930468811142872899794424299953624681245365089369955010315852272570863590878860857551636083468886151989555761203969998409795533082736501106809059815676681719298502845770739658665237813750846241844782852292513140511692856701973937847766050564141678259053603277533047191086292210563871495613417280012378032354236409416607540631334161097002870857244462174918458513992419, 
                                65537)
            c = rsa.encrypt(Data, puk)
            if Verbose == True:
                print(Cyan + 'RSA Data Encrypted' + Reset)
            return c
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.RSAEncrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def RSADecrypt(self, Data : bytes) -> bytes:
        try:
            pvk = rsa.PrivateKey(20297768998920710948566957692911632459181885511139138802377399903332400110486012369702459168570678588699444962080509870646721226080363238185198146221155304361042885813184024656100646116965161860597941527466729184389920596184769813419436181167516470318930468811142872899794424299953624681245365089369955010315852272570863590878860857551636083468886151989555761203969998409795533082736501106809059815676681719298502845770739658665237813750846241844782852292513140511692856701973937847766050564141678259053603277533047191086292210563871495613417280012378032354236409416607540631334161097002870857244462174918458513992419, 
                                 65537, 
                                 20162733411641320223120641969669655076143246237402827031654959963178701795821442716023006764623338675907084036138414530554834651251319516747708691535215702110384254838092881717759558155859270370733884544297290639378797026599092110157906447200611711464252139250716574891275414137834824913767837043920131529915028841419334169197421272313278691591178107025967557938652517694738268339400935311125049497766074939217160809541732185186606366426777837728509065803146093277775856466763673229504602864686155932668354991899234454416676577490481577701659336090319814162066744433526472571027843269741641194536998493164307062268881, 
                                 2331397915236034016851563210041123532860570149306846420039927911042796419560865361727275185277497266698788214480254857311709101551194252821723608740692074006933459556769971245555282687424079660941660426908801961406674401341885107720129202587081973086588092762072248723438782083576484216148323984214264144329808000859961167983467, 
                                 8706265398228142515451891283339361981366160308286588887413580587340018961203850182442536481776366649421619081954306833973897036125874368277382846022633529107255869818603070518528681046692283530434941449490538519922259409699807367155467766510965588816783421308323169399634892534262819044457)
            p = rsa.decrypt(Data, pvk)
            if Verbose == True:
                print(Cyan + 'RSA Data Decrypted' + Reset)
            return p
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.RSADecrypt() : {str(e)}' + Reset)
            sys.exit(0)
    
    def DefRSAEncrypt(self, Data : bytes) -> bytes:
        try:
            puks : list[rsa.PublicKey] = [
                rsa.PublicKey(26397084739803808696145894728729787828670086999138001950766280460421278988541464219188643122131944649746677409769728118784136467498391384303369553082390673362434705861205484699417477200767418597666782483309071624199647792067712380103250339059265097708525870367612440672993180119184617414685764587680902510849185902123067085697383477520594597242581555924426589527492853037093662484634159656134523265263664908124225111023723699526535471441139746945865507318056043518673757440827266252877054798983818431342057696783709154555130306281357032790155442995170802447005375208254684962727369547058309773587059914301979118122977, 65537), 
                rsa.PublicKey(20033854480651168539686499724608781178696438526116049461176586996886836973542247832182543269994944777638624820359753452246481413829854619360216378666556829449257116261375661255734758835298437743681961218487452705951409110156267370275793231660714975700648824470213558332617297117235318665284008709376457734997873817704581770792138977440806705705136318127872128613989957812194215982334033618788270917946821471987667646381564557536283165263229562791582600001939717384229718051874892638493053759499702186760263772506978492904485106566882616243099391863398717912272005849843675860316156434801867570907628997424014393064809, 65537), 
                rsa.PublicKey(25033810564630428449738987838958272567211641498437534523097430637042129429364230058511959550877171153452800986980859907023962886384330958857995001050707869312078067469607629156091015157137871212775759545002867038872891798083955335251175690108669275162658314423638915718121364261332234396426037737195249380039938505230293580478333678578924045325848966117273643166089562334506033235783967430449578834230736492904349863106602167764307133169173285521856862864138784350066496276680181491742184614425251634787111037243466570605538023228197521435653018080379298900815899036834468019916287936422110812743497308993695023767087, 65537), 
                rsa.PublicKey(16845542583777044702622877440460948246344353454160446822273615548772464812755337374558957329836021142100104380078560726569649123950938542220893120501879390808721899322740771643365405036950242469824359503160045318383746076371621717304066837990597867268457015978982506241682795663538633284304168431341308205596803121612646959635840950221005898743832523674228396160112831083292615679485186108339926689731952557338032395707011492761326667749203154944563656860969745814580666437408172813055217347659748632385785933425468002243278180215005442222778203450873307248871911514133715887504051741019609711520421649929596724639599, 65537), 
                rsa.PublicKey(20409373931827704650265386550502456886259668385148024392016425279763243470838668963157522311322872769861831410427088865452143055754218174018425044463775197569862441118854885778412300126063231581113194751883459251337453633164779209943189617235539159380623956974089565269681557437846827415737851679617467704352421624151529264561970014337026139665497535982627750555524730606111353105940274008140868330090670516488804924701404861272826848394992847968141510511534252078306681788644584219161594037780811654965702233323357198169996840909005688798053538922268984086773091390854438264630370439409096266021768292407983900146411, 65537), 
                rsa.PublicKey(21353552800088891494369702538154995086655336148850701089524718456645610652307679895463596860345027918360074671528790124790075394902844546979161961722731896760629534862494509853830265018564345471679277955152546682409761584260941687044007162817227969922670724777041251921059388011436279898211085941829471810768007869903368555152481861305612457165111183948018025649921292534830628038491631335440624753436326295103358208441071484691464687643525300248171253135805572430451265827337654085160083990494561668370682828844091877214398128118595872832056345660855617691518323527552690389135213434623314478181686825447670008055219, 65537), 
                rsa.PublicKey(16269849468219387251147315848438866242807079269738849410587059992515024647877481840022921225728019091039734644725232272355436322999125142707534261557114194265857146587222587999104922876654359192849616695579589954385385048875483114837340607904909142449906117114902623326589978692267941526520730089983532128738650354924491495758316574177111916974450268166726526265838866429949494789923621840945675587762948058955896408557801901788516204260128980599324060540849446868391026659946950824837349848198958059090680725724834095043613883149890675376117311806851182608768739647697440178056338741599813902498243215964514041200417, 65537), 
                rsa.PublicKey(18567404121713582297056754996704469680501041946262201560667954954238099967467750163431556804838228295329326888383956348772145939857776081760523682818213864446254054191588738774896119076757197308255061726400953674103734672238049904334845172428882571359728562244560188824304658815177495072515234467197814240271522989514818647085615874829868769270469893529160500320799354258542767565783124429482244994331646862702034781405779267889888780279621909036039791616724235292861870726514158781116773080222537185247267895507133263327866383616722775241970514281234709599686926255648756684037046400486428109008246119901159454361007, 65537), 
                rsa.PublicKey(27868748113376254333045863476610357864147973557257273414270919486740048343203864680264232516626466120670388748167991543387806757262296273776701090653627204986293915814222579790988476234522010003882554319711833214284892204828081946048076255105591214125058373260274767802706615633615865168622771076289396887171826179206131376711601311396599743751288370717453927681989477643094178927062553555718501650100598448819509232402518731558468420088013291474103624672058590235406391773877139523297791400541065967834381829260309403242443551777487005498490249462447250160523819869500263448765388185589171550998784547537391635392301, 65537), 
                rsa.PublicKey(20273687609986273782914992910721150616496859199668714894745745711106242301055266752106877951409075976853066882284909604993652500900409071376185250318740924633437221466577473101547960270339044428429246333726366984645512141244394749869960848163317631081250150179595190068597965006108493908791154170932789276466930521701440700420404108493873639323994847831450204579726074992585909082352594345140619426609938138728349078105450437949763751186057065706380649652658093864289383778783725632358296656535541805367746213992586397351153932206843695587600959882349203003905250190409989776229997612648623102093224190132268193954861, 65537), 
                rsa.PublicKey(19784463652759663631742568107215702189061325585147164593136068283427688868071523057465381014056511444581707607370662076761228402985332537584632791922927174021432222181636344739196509816154979793064394142678653592909969017685018852097384167930644443737308071390304966010455611139781320762242134556890368809575125986427726263575753566221761537865294814611109594688305744306108633902580996268209848620019727171610319265029652042209151952676112266782721265290106101028623006381990147552170118499999337986366912036510671192496371956459744762980126487576591992266625851876907747798555116093774970018836003619630249937242839, 65537), 
                rsa.PublicKey(21024070280780203617449900582386096390647324019129392564337977051846110261485730473662651878234623609684155566218197803763044984812241723774461709462735300537754879686572211508767639963982628551476884978947278925065108867872169810494504088353483506687230200795390240217040971507466334321659351494992606937670588219892054743406373110631672510523299482256270091614100971345627018947357046903602391134163803755509746382235974828768737655467441169092499107605342845367110335055678598236491423424514327701093870906850407374830417878427812830562434820402194761833997766070477299467333476738678185751272309567083394378789127, 65537), 
                rsa.PublicKey(19208096651877972875768763579990056141469885573577911100062621239816421426209858568143796999678224305781418207501324158827907474976734995811751548694747889123739125003666618539747781732164969348446825809899918105008570969729180775257450770420438210065211627212374133060889492500344670909825173707307510115625816464332104114356230881426428926893498936572918022231230106887241118424114551046307279379349173824655277506041863980405095949097216793177056881494594302398626574665928871164585284853741158477025792224125838639341962140998658230399738035078329850751200255696374479999082770565530450638746443919071807164405501, 65537), 
                rsa.PublicKey(18982929552499551991501594899476008163909382761798449506949431551827576129428418875084244245665435883554218424082212078686645432708464437758374287621847200116188825347192317697650509359328497464801989336623448973092024253216304877141045297532049584155220382685487648886318912442252385133794270294289447194261524621436733934583789325302981630876278455914615026442244068623639019300015877537875145080581341871932496860031861230554851184701156672782378931862063700339353676931902623639852582455545107021683665273316877683061573098684398166428191733626028889741882348100254378520977633609610785584637922215489481358094539, 65537), 
                rsa.PublicKey(18339959000108161733234013195029039129142103887059656140351693949738617286026738477268335028822958487279168770959681735022445057417529908373963940797762181913817436972405399551250705879768993345342396088829122287271802297641030773136243426954236963729493274552562449584086760669393026187192797009132004847972856614987490564610136306940085220402368442505230809680722581991934606088327436985653931569444616397309411688960620147546822200811049244667508192522969902689664355435225564809866431629815466879853431767648628500207817500363233863529817946916325460449432465863932110130431228109199678985519892177150138950711117, 65537)]
            puk : rsa.PublicKey = choice(puks)
            if Verbose == True:
                print(Cyan + str(puk) + Reset)
                print(Cyan + 'Key Was Chosen' + Reset)
            res = rsa.encrypt(Data, puk)
            if Verbose == True:
                print(Cyan + 'RSA Data Encrypted' + Reset)
            return res
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DefRSAEncrypt() : {str(e)}' + Reset)
            sys.exit(0)

    def DefRSADecrypt(self, Data : bytes) -> bytes:
        try:
            pvks : list[rsa.PrivateKey] = [
                rsa.PrivateKey(26397084739803808696145894728729787828670086999138001950766280460421278988541464219188643122131944649746677409769728118784136467498391384303369553082390673362434705861205484699417477200767418597666782483309071624199647792067712380103250339059265097708525870367612440672993180119184617414685764587680902510849185902123067085697383477520594597242581555924426589527492853037093662484634159656134523265263664908124225111023723699526535471441139746945865507318056043518673757440827266252877054798983818431342057696783709154555130306281357032790155442995170802447005375208254684962727369547058309773587059914301979118122977, 
                               65537, 
                               8453173282790828586996870358299160125735067455802207103479437997205569100393971490426965732398234926289477986463177808397129438994594503599109156820424081997305600987367738947261464424866957811758743365994895802021423138259686585001249902586886744977780985419001209887607120728158560289331972805467495456127051913182345439704823255530582726780103771764563914172846429929763096374540405062444256294573986985487465522340632363131412384722837998517306621350043969516414366539254229479940708448055942306158235316444016855023785610477176904127565140399068280678502043674632847904122875096746848815850500797827295139672593, 
                               2889391039017071853683865899148799046828684930227862769511197731538129813563923098108266598400010295621091372997953179306353773112032113980216311483508535202564196918293085492401952089514743562851473693023391681141523001482146472040303335316764414437430852604890375789029395193861865576351519999269337713131845182074309211501437, 
                               9135864403034802433254741503066701786342703702408937253612524500222535163916090189576301096614481503655918065953796732641185397722093195793493068322841581392893749013636312372723767880228874553048843845769405611111372382287959376945416508202656281001052520319670547881036870350915650714421), 
                rsa.PrivateKey(20033854480651168539686499724608781178696438526116049461176586996886836973542247832182543269994944777638624820359753452246481413829854619360216378666556829449257116261375661255734758835298437743681961218487452705951409110156267370275793231660714975700648824470213558332617297117235318665284008709376457734997873817704581770792138977440806705705136318127872128613989957812194215982334033618788270917946821471987667646381564557536283165263229562791582600001939717384229718051874892638493053759499702186760263772506978492904485106566882616243099391863398717912272005849843675860316156434801867570907628997424014393064809, 
                               65537, 
                               15847461494818467116810771300535093670231789158351896427458025590011862037969043625982382596137722617183294748570888787575905052958898380714288684297902545925330537272414621218850441239903285312235229465627455073957199003444179822235342977489887937657705362744477337856165920276358597284671013986661638415694153057911767402801010497956276515884755116601898311092580871566304014390379221452560481639621161997991117435716597547005091400891030208229587283578591757813287595945369861631925845682687009026810396725536960355626477817734574706183723043699819735000268703964009127528230956493060151402672848358094041246593313, 
                               3266383774748756768875921088642951352878474964692427657360208928532130692491183398768338248858692057279946109077860213576361345615517070913815532575439807790401843042002580671958720207293850936409545024426021799163640387998041898558478766873453142553931611748549058508226058518868935311232198711395131710952594852126352407825981, 
                               6133343741028143466937548195952281390897019790096106565055763575060559498719102199280079081724863304064115458604022260498263925521642869258977176556956563170578128494873424322193960460563251753273097517764520192723639939796884188726128425661168718952554697179292040716377017015397003602589), 
                rsa.PrivateKey(25033810564630428449738987838958272567211641498437534523097430637042129429364230058511959550877171153452800986980859907023962886384330958857995001050707869312078067469607629156091015157137871212775759545002867038872891798083955335251175690108669275162658314423638915718121364261332234396426037737195249380039938505230293580478333678578924045325848966117273643166089562334506033235783967430449578834230736492904349863106602167764307133169173285521856862864138784350066496276680181491742184614425251634787111037243466570605538023228197521435653018080379298900815899036834468019916287936422110812743497308993695023767087, 
                               65537, 
                               1935491678456175610034445448830455576209795801952835610853940232813410284550537157735021423688826559570095405664464610050664814460677250538374668817979717927343326180150172527486964215652495436701935908182088397179744918761789549166390088374210403546839032595092518515399254660911705321981091774911202091975483773076836884047686952117167644693353301758385672481078244566836049510718374319136725464098659508120400215371521113824188671331043571694137003251473458658424681002666854780028680889662962380593541227447741485118615115001346109649953337491346095999832603177083584108380103247378421378250519691429861822895329, 
                               3142206831039492177834689138590626100338780325933564479139938669481609879912565561847114462298530670415443230195890595048270417489716586747981883899116993900202351162445480237983127799629347069098834344507451807073801862849738706320359504132195041080930307624626660167671946003015714276164100365178208279257239322248408983098289, 
                               7966951862410929934735492133494231030970686861765273593962958324331629171248466696286882995338465031353283013375305215762113420300752287102449023374564101202722785046758671810622886009549117449046924100300884118489854886313307069234477127655964773768602309069124190008004776317250854741983), 
                rsa.PrivateKey(16845542583777044702622877440460948246344353454160446822273615548772464812755337374558957329836021142100104380078560726569649123950938542220893120501879390808721899322740771643365405036950242469824359503160045318383746076371621717304066837990597867268457015978982506241682795663538633284304168431341308205596803121612646959635840950221005898743832523674228396160112831083292615679485186108339926689731952557338032395707011492761326667749203154944563656860969745814580666437408172813055217347659748632385785933425468002243278180215005442222778203450873307248871911514133715887504051741019609711520421649929596724639599, 
                               65537, 
                               1133283446783847141215866863527355857273482984869515083684092511932767709224381379746256967319941669828026308982198975287937851709716466006254753319388837360203470621388895771481728959334629584043450280748777634141842569094137359836331090661771915052361673305939146894419632361575016161107230440032009877666429877920106012701619309126776480619208968118558300546904031168794123414025936516363235387581758388263409381680298442484545289631346723675955450437448984211638052124192110396717050440921423470745592466766845617185562506726960179811630312230944860037465118533471853621986917296905769637352445085112641814119825, 
                               2839025948286805591174881819045745204892702698692106989246641967158881956126470292171081069396485435245241266230388467648701761971650143427396570319719886494642086428212264619095211947783419249345605383416598914252523194824675349446465567719823332106434666186595876385607991129986140271744853281085083027644757629684083376625927, 
                               5933564148627240841689467115932225658057160080376482391308640230689597703038462195780929226012511704162656610800975514767940285537232096342106323787071760660091722313612407574430011338655838668844818581644050621034902045535472987248616839546788402296599483451554417337402840153155313998937), 
                rsa.PrivateKey(20409373931827704650265386550502456886259668385148024392016425279763243470838668963157522311322872769861831410427088865452143055754218174018425044463775197569862441118854885778412300126063231581113194751883459251337453633164779209943189617235539159380623956974089565269681557437846827415737851679617467704352421624151529264561970014337026139665497535982627750555524730606111353105940274008140868330090670516488804924701404861272826848394992847968141510511534252078306681788644584219161594037780811654965702233323357198169996840909005688798053538922268984086773091390854438264630370439409096266021768292407983900146411, 
                               65537, 
                               5958975390779607374198211264535522109931470078731212089983281165269537266193111228924412002794805536587059890421019354569582943556417973966500804519803140294784897245972324631428343728156918020425118354170773651133591334217435192063459318031067058527980216010790909431853099799703969400492553165085930129877388614824058632387282908704245620521471575101531394345317743029111645001867902192282903967706239994648764553783988319065757143246408286855250793287608143568222221819332333296589016714263150677179838306003845659965763498751768693782532858697969570095139875792147512375885478662171426180977421474408150530760473, 
                               3309909027626945440771890693241802280000953615551679048712563772281994845019724621968024487639502181894270605799782729021448928258426455818963548119442326490756255304620603470547643028494603917910880656620085472867534318822258238147323354539423792884723835730277755619682440322702685096142118082774851848294661908616699207065981, 
                               6166143468438556911305242534781516144466402283392454861173917929656133929568188340306999247198814828698633594606706706934707013029410038091949584629566020688686289304749911895133524086986965396269388240777877913546271758030856618374578959974511539096738633993598605199420406875321205521031), 
                rsa.PrivateKey(21353552800088891494369702538154995086655336148850701089524718456645610652307679895463596860345027918360074671528790124790075394902844546979161961722731896760629534862494509853830265018564345471679277955152546682409761584260941687044007162817227969922670724777041251921059388011436279898211085941829471810768007869903368555152481861305612457165111183948018025649921292534830628038491631335440624753436326295103358208441071484691464687643525300248171253135805572430451265827337654085160083990494561668370682828844091877214398128118595872832056345660855617691518323527552690389135213434623314478181686825447670008055219, 
                               65537, 
                               20828975538265141318042815114464109905925136548630220616598969693119672126738682769691950447705519015777415712144604823343380834794911933026181954118270320036265991350758907661714868728226237285320371726490941785043697892748359235663247415924087651757733363181438212178732067342220227734756467529772981923217711167733655656808268180940916794350645100910917690463814124800056848029637564236053593268279521474561042811325670269944288023218515363182349097922224167748531157317615597387744042945574111055108082546016485883138777319914423328770849237013959165326300305834273853413402714253604597756871857341005125888169393, 
                               3214267908719760743462109899605031441938640684013610980650925379630891724018121768001453063304905315687802924028783587070324257356104847115572323046747688132431235532610894797806246938444150413950088994870439201962172090361063088171509789221723774708241959097516671555747933176195479075791621371224878599926563151326211360697691, 
                               6643364338784686842225837321814421984853044719179991559197004810084926014062662382415859733105100489234079714461198755475765713870835097636548960309753362254759453144567408004105622987503653759423617961562108641199115297929309863307375608591157358767690112133954153911561258280688153936009), 
                rsa.PrivateKey(16269849468219387251147315848438866242807079269738849410587059992515024647877481840022921225728019091039734644725232272355436322999125142707534261557114194265857146587222587999104922876654359192849616695579589954385385048875483114837340607904909142449906117114902623326589978692267941526520730089983532128738650354924491495758316574177111916974450268166726526265838866429949494789923621840945675587762948058955896408557801901788516204260128980599324060540849446868391026659946950824837349848198958059090680725724834095043613883149890675376117311806851182608768739647697440178056338741599813902498243215964514041200417, 
                               65537, 
                               7366701452918841223897118429079373741383604227386523908780695152629672420176639091213210315581324114736913283299152271997119450824359361653773771723542527131926163355497552165729885125071966289098059505693406050115689090747685825559351895859900115859110336439989936136735447574871582416923503448407611140985998820145355533929747417872715412353855339918024947258128098309133584018839963864359323011653866790120403855437911177717197837689737322770754172995695213598240294981579272001501274017949440872579976559136334152336508979430874155738628194821148703997186315067351185459362757941025076076934477673409431876811233, 
                               2038794631048090631236299661764339757976433732636906586285607905274649837726670228962070513970612643561111447134054225732174947980635902222575671896397288910787009970854143866965374098858489579191708396631172715739232436870243014432574996840483312046928043376310723017401421737642660013281257083679732217638797341015988192505557, 
                               7980131603473708424233887939678259481705573310410868838541590101523356954314476745966271730553313239459616792109567188068079901434367044430498142817896132671691349985507710869345311294507123555104769407028191507308969044086910563140603258541851626315249239609088530783323232829703414557981), 
                rsa.PrivateKey(18567404121713582297056754996704469680501041946262201560667954954238099967467750163431556804838228295329326888383956348772145939857776081760523682818213864446254054191588738774896119076757197308255061726400953674103734672238049904334845172428882571359728562244560188824304658815177495072515234467197814240271522989514818647085615874829868769270469893529160500320799354258542767565783124429482244994331646862702034781405779267889888780279621909036039791616724235292861870726514158781116773080222537185247267895507133263327866383616722775241970514281234709599686926255648756684037046400486428109008246119901159454361007, 
                               65537, 
                               17287118188179491960294323456809334131327533721058745667772972143944647814439891656198280866039321514936674978644311587185541006732712528142326229125559204430802903377670043831219179910975031895800957572387100283602570795590602698669508563578826567270822854433962091668544816997795144640959865249945517943144307613159656420913494994867360173651789853798692253257827035017326969923304608445941949870889463106790257496943917778676345846418906580572411014361637199707297952620238791992481488203269256095445991910983756328748114618450403320541644758792115056740364567097309541450856106758709101444746946893564344785736577, 
                               2423675535035888967834110108014050779473606513952182578239781401341546148889269579205966316321758726793099284162796178554683354067849910174470905500856380334754796885726380387271394858485893420313704706180492228332096560653521175115968687085724974208424535101450599223438205717623858537166376992508252053232080252816844574525519, 
                               7660845626119934595452709206508635212546347523932458881305331623270580068179675105542361534174081221404997648150291050524552759471138900195577299202841538139931391878466394405027248352211869962115865769844003492856796365551515509270572551260739733537609185658231426578541255272612362171553), 
                rsa.PrivateKey(27868748113376254333045863476610357864147973557257273414270919486740048343203864680264232516626466120670388748167991543387806757262296273776701090653627204986293915814222579790988476234522010003882554319711833214284892204828081946048076255105591214125058373260274767802706615633615865168622771076289396887171826179206131376711601311396599743751288370717453927681989477643094178927062553555718501650100598448819509232402518731558468420088013291474103624672058590235406391773877139523297791400541065967834381829260309403242443551777487005498490249462447250160523819869500263448765388185589171550998784547537391635392301, 
                               65537, 
                               16911244697207077812089368518566875534420262758419892677604104506891755535970131291780647007853852497870526422111064828859875901087389726594528673485269394618306036864913221168314398147164286065038151009973295925948637839599127071919464494702141645094213138321678856840347275541041996763520401577982332785599427357571393779495731919181653810307902603173067394346420808472111370922179637726263706176028556150532531632564116647061137130648395826262665500109811512421329497161567165164352073036872214223341172462260057004673568721542832366831583153666168439566297976003518026416937840574739865612200347256285486488196673, 
                               3078395653018206042562915529487907506639084119527408856042111286745650485099191783921161603587857964376427816708469772563160323935341168028635291430891398530945086601066389462090966033191242251059336693069644501270994132192356891655623691430477481419772593212477153687674779794262034664197349442638702228011668542635319072957181, 
                               9053010481629417386295535379809715148715167509588116633011926524137459372578663999301318551552008488324814862359206786194347855077365359886089939493327597965985934872303974167038287750711547134817715365928661471122163735205304201067741743810209541266591441114200555183697308551097481921521), 
                rsa.PrivateKey(20273687609986273782914992910721150616496859199668714894745745711106242301055266752106877951409075976853066882284909604993652500900409071376185250318740924633437221466577473101547960270339044428429246333726366984645512141244394749869960848163317631081250150179595190068597965006108493908791154170932789276466930521701440700420404108493873639323994847831450204579726074992585909082352594345140619426609938138728349078105450437949763751186057065706380649652658093864289383778783725632358296656535541805367746213992586397351153932206843695587600959882349203003905250190409989776229997612648623102093224190132268193954861, 
                               65537, 
                               4196913496264457885054361792876601773258051005720515967728390558960257401138544700334681373373314826402880180538617401024595014720171046452549022553280713558781189002198095389912586431903959835825557852963449973002817694130990182209831985398045841293915204960351678344456850195124493596907588494486254929189019092368239650979967503889045330168914215022675805909038415547732137622993255760361415901067535502948809715871060410103492740294290221633495426819058249492555873774985726228122088933635272758874352055427332171672329340889316772029769916100492537127557377234691475705118986986559703328853000323963160268579265, 
                               2724366027822128662644809566309720375130189219934133762029771239343415300935077574475880389822333751432877852221011152206188260105312015325174319961626230652061212313602606817117629246364213905649738485054108315632891604525228036616691071134516244977880179079432371906156091734913316820301790308352393538633887213244723179275133, 
                               7441616656111791777790534680365466551693242410087408671706545885370091506707316974276809078366026593587461690495679515557014737108078114199520465106211821612564772524046388802562234105003489732071174342530643024032641090527990106466794496627708314785504412119383019415769332487630920047217), 
                rsa.PrivateKey(19784463652759663631742568107215702189061325585147164593136068283427688868071523057465381014056511444581707607370662076761228402985332537584632791922927174021432222181636344739196509816154979793064394142678653592909969017685018852097384167930644443737308071390304966010455611139781320762242134556890368809575125986427726263575753566221761537865294814611109594688305744306108633902580996268209848620019727171610319265029652042209151952676112266782721265290106101028623006381990147552170118499999337986366912036510671192496371956459744762980126487576591992266625851876907747798555116093774970018836003619630249937242839, 
                               65537, 
                               8582817127906526034363381812659255518824519702020523315797969961489427685248660635164841961192008741335467430385206730616269965443581326213721941913129110038655103359111691369456886500497462967432347984657472882494214400137369287333578425598305570592114466296866815518611829658286505799643566847154094661062936948356461444087345624279619328147007524139403505202260119744991961250876929791929771720510902358561408476820888051748687997409870381696956930192950892324232442422349085243906830926243987739038279490788365979038467804032863383169695822002716576817004134327162996876426078710679033698660099154997582609012001, 
                               2310405016080117581115969740398569820605536296866682197605749266920345143393870986684855674554595155781051801593636590763339693743687030247687013626699648006511213802249082178811376243781863479269370638717585091487137882998053551963602907308487155465461753512072218925907835251128038626149749177197446500690445762851084876190247, 
                               8563201479854128157142108141009228337659688966243688308440162279261126852702100911731871753393514390019499696218035213427654313806769816952371616401383167905426612882040452357466707844257710588550960694932907616934964214988054623261720631995412936242871033148455546245627558123592923357137), 
                rsa.PrivateKey(21024070280780203617449900582386096390647324019129392564337977051846110261485730473662651878234623609684155566218197803763044984812241723774461709462735300537754879686572211508767639963982628551476884978947278925065108867872169810494504088353483506687230200795390240217040971507466334321659351494992606937670588219892054743406373110631672510523299482256270091614100971345627018947357046903602391134163803755509746382235974828768737655467441169092499107605342845367110335055678598236491423424514327701093870906850407374830417878427812830562434820402194761833997766070477299467333476738678185751272309567083394378789127, 
                               65537, 
                               550808378047509187347017399331018012767466550816259014495144828082148577429101106600527538259744094753005097993448672186110872315220700363470264967079916856482981040051337216542625353894108262857405915877328500150095242780971292012436692550817571463173081690734776423282410669977565284194940913023458249558507397626805783844462283894496544973372568072273286865205914110987620514698548497673395520945763101667810872610025576455092438452194261201659889489584007285062373184210005653553316566685136401564801273310034802967284028723027905658566398031966109467325187369249003832038706110109032927898463894990500617969609, 
                               3065754271358655017181511523987966577871960782538736391886501397152802070139046782748840815501262201566442024213576926663795209640792809421904876761177548873939184293043165469341542170313990827447759417015468679040170169384608586474976135227122012303795660991076290229262778047592291173892920913052620281608070201890455666440443, 
                               6857715400478895584213385282460606862336274121226663131979872670007201841620891744424580723751498591216506812579696879489348193565209635024033786022067795226711281323096442349343690919642188432964521056788748866987425094890797661758398262563538205892109501679327266005748808412252049637989), 
                rsa.PrivateKey(19208096651877972875768763579990056141469885573577911100062621239816421426209858568143796999678224305781418207501324158827907474976734995811751548694747889123739125003666618539747781732164969348446825809899918105008570969729180775257450770420438210065211627212374133060889492500344670909825173707307510115625816464332104114356230881426428926893498936572918022231230106887241118424114551046307279379349173824655277506041863980405095949097216793177056881494594302398626574665928871164585284853741158477025792224125838639341962140998658230399738035078329850751200255696374479999082770565530450638746443919071807164405501, 
                               65537, 
                               8879388683725148637323808862465153132764265275144062051779867450165224278322991213825540899068487778933333018210478305626596958388317491388266550486840747194604582619147716179870894233145702601286983455707888962102929125515590594125451707289891145644989112379664719703567573504897113842317601465450681946838325075582569159999170405125659414696172039411234075505590441503177603114131271094902334861334816183071225723895744419923258962713547450180697011732002776176329252744858120684247460183695320720135340623688885949038438075593551771831081240157738217432059177367350929567522474370599052655361862225853430654676129, 
                               3129634121566665997373419756753076632907116503563766866563867810176783051234337711957021725475847480892355740691116331646886497245647903319077871283796789684132536298610113288663478944846257735852133830721567824281034104511962262309614597731304032140632529393245453332362480468695013600127325345930860607556391321771541116243503, 
                               6137489529371112787097185831825184422730992231859595033570420887120634720248931154056434365419864763908801362477329790378132564604933027705034025156859029356144221499910363745886372363463172578554429979309490360585198178559128213501681118751625394640670898700787751204233852391489813163667), 
                rsa.PrivateKey(18982929552499551991501594899476008163909382761798449506949431551827576129428418875084244245665435883554218424082212078686645432708464437758374287621847200116188825347192317697650509359328497464801989336623448973092024253216304877141045297532049584155220382685487648886318912442252385133794270294289447194261524621436733934583789325302981630876278455914615026442244068623639019300015877537875145080581341871932496860031861230554851184701156672782378931862063700339353676931902623639852582455545107021683665273316877683061573098684398166428191733626028889741882348100254378520977633609610785584637922215489481358094539, 
                               65537, 
                               3182117949612586450076087119728449970073523033112863974294619146869367706149207466952645181849649489856518357675315957343965801360074313948052244134055775218219485714394232299714489461244531686655090328396862999807574018429807976872171805830097452302199538034740182044724347652327459344795115257078842919801838482831394504021581200348610714866685946581344424832175969034129850866642906078586713698170274556993267414070899873344773757575154465039155786105601466316796190429968825466063007751290015121177021720944716053775139736751997643662964239037565519649397135504930204983790343870966710319289783333154280018793073, 
                               2401679399939781640635430710254632739400652369692097621436393135098597344565507967042500650363832236136074931812665568140162553607213989777754479647456296094642088885187971780371330273207171613580432708812682238404672312985228857975965528011779827339472780373209753907481380847612937332913824087087426955949132296905179134631189, 
                               7904023140214101556346312961762228361567884908184747669873840576003005405734046221993280030639867811828386265888782361216475782009235021400703457451421936214682151948725438970011299531188601504565068623130848396957863337933694248515288244211544590333264622510133233158612392193254563565151), 
                rsa.PrivateKey(18339959000108161733234013195029039129142103887059656140351693949738617286026738477268335028822958487279168770959681735022445057417529908373963940797762181913817436972405399551250705879768993345342396088829122287271802297641030773136243426954236963729493274552562449584086760669393026187192797009132004847972856614987490564610136306940085220402368442505230809680722581991934606088327436985653931569444616397309411688960620147546822200811049244667508192522969902689664355435225564809866431629815466879853431767648628500207817500363233863529817946916325460449432465863932110130431228109199678985519892177150138950711117, 
                               65537, 
                               485244806844798395493046353665568363671397960543836973730409346000683009200457215307128689747455788591819562214384059821610994240841003724925667536556748454133686859486259102825407388124562223794554447381321971498989962679242982752006440672271341305017644049531459901716685887372438582916347121458248378147843820788283493856967851519982693699309954863844144549535848047250319380111155893997806082801270839345060581230006360858022434022070304813879128209786997414478219303613440804782247575195811539804001074123510611499801429985882044880401105512883851321280789990050787498103126791306011655268386228959288974681705, 
                               2115752494620788759915159969188755553552041725398046657945581432406924949049631350875053870751630748461327501711189468157183286338425338853808983521348646932263903593152986754784539377289454975868209537875942900114264253495921011430633670790141442232881433250587630769630984464466550593523961616940193797838498390313560222713739, 
                               8668291327429239419105645053584072543265824079055554170486845650379587602580909453707461404820603645598996698915380556930318061990820460451293277708849151752455462407862570203516767421153310079094834772197625837393692444360111085349847271461833894932283492362088502950004924492333322164103)]
            c : int = 0
            for x in pvks:
                try:
                    if Verbose == True:
                        print(Cyan + f'Trying RSA Private Key {str(c)}' + Reset)
                    res = rsa.decrypt(Data, x)
                    if Verbose == True:
                        print(Cyan + 'Data Was Decrypted By This RSA Private Key :' + Reset)
                        print(Cyan + str(x) + Reset)
                    return res
                except Exception as e:
                    c += 1
                    continue
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DefRSADecrypt() : {str(e)}' + Reset)
            sys.exit()

    def EncryptFile(self, FileName : str):
        try:
            Tag : bytes = None
            CipherFileData : bytes = None
            FinalData : bytes = None
            CipherTag : bytes  = None
            FileData = self.l.Load(FileName)

            if MinorKey == 'def' and MajorKey == 'def':
                CipherFileData, Tag = self.DefAESEncrypt(FileData)
            else:
                CipherFileData, Tag = self.AESEncrypt(FileData, MajorKey, MinorKey)

            if RSAKeyType == 'def':
                CipherTag = self.RSAEncrypt(Tag)
            elif RSAKeyType == 'rnd':
                CipherTag = self.DefRSAEncrypt(Tag)

            if Splitter == 'def':
                FinalData = self.i.DefSteg(CipherFileData, CipherTag)
            else:
                FinalData = self.i.Steg(CipherFileData, CipherTag, Splitter)
            
            NewFileName = OutputFileName if OutputFileName not in [None, 'None', ''] else FileName + '.e'
            self.l.SaveFile(NewFileName, FinalData)
            if Verbose == True:
                print(Cyan + f'File {FileName} Encrypted and Saved as {NewFileName}..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.EncryptFile() : {str(e)}' + Reset)
            sys.exit(0)

    def DecryptFile(self, FileName : str):
        try:
            FileData : bytes = None
            CipherFileData : bytes = None
            CipherTag : bytes = None
            Data = self.l.Load(FileName)
            Tag : bytes = None

            if Splitter == 'def':
                CipherFileData, CipherTag = self.i.DefDeSteg(Data)
            else:
                CipherFileData, CipherTag = self.i.DeSteg(Data, Splitter)

            if RSAKeyType == 'def':
                Tag = self.RSADecrypt(CipherTag)
            elif RSAKeyType == 'rnd':
                Tag = self.DefRSADecrypt(CipherTag)

            if MinorKey == 'def' and MajorKey == 'def':
                FileData = self.DefAESDecrypt(CipherFileData, Tag)
            else:
                FileData = self.AESDecrypt(CipherFileData, Tag, MajorKey, MinorKey)
            
            NewFileName = OutputFileName if OutputFileName not in [None, 'None', ''] else FileName.replace('.e', '')
            self.l.SaveFile(NewFileName, FileData)
            if Verbose == True:
                print(Cyan + f'File {FileName} Decrypted and Saved as {NewFileName}..' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DecryptFile() : {str(e)}' + Reset)
            sys.exit(0)

    def EncryptText(self, Text : str):
        try:
            PlainData : bytes = Text.encode('utf-8')
            if MinorKey == 'def' and MajorKey == 'def':
                CipherData, DecryptionTag = self.DefAESEncrypt(PlainData)
                Tag = self.RSAEncrypt(DecryptionTag)
                TxtFileData = self.i.Steg(CipherData, Tag)
                self.l.SaveFile('Txt.e', TxtFileData)
                print(Cyan + f'Cipher Data : {str(CipherData)}' + Reset)
                print(Green + f'Cipher Decryption Tag : {str(DecryptionTag)}' + Reset)
            else:
                CipherData, DecryptionTag = self.AESEncrypt(PlainData, MajorKey, MinorKey)
                TxtFileData = self.i.Steg(CipherData, DecryptionTag)
                EncryptedFileName = OutputFileName if OutputFileName not in [None, 'None', ''] else 'Txt.e'
                self.l.SaveFile(EncryptedFileName, TxtFileData)
                print(Cyan + f'Cipher Data : {str(CipherData)}' + Reset)
                print(Green + f'Decryption Tag : {str(DecryptionTag)}' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.EncryptText() : {str(e)}' + Reset)
            sys.exit(0)

    def DecryptText(self, EncryptedTxtFileName : str):
        try:
            StegCipherData : bytes = self.l.Load(EncryptedTxtFileName)
            c = self.i.DeSteg(StegCipherData)
            if Verbose == True:
                print(Cyan + f'Cipher Data : {str(c[0])}' + Reset)
                print(Cyan + f'Cipher Tag : {str(c[1])}' + Reset)
            CipherData : bytes = c[0]
            CipherTag : bytes = c[1]
            Tag : bytes = self.RSADecrypt(CipherTag) 
            if MinorKey == 'def' and MajorKey == 'def':
                PlainData = self.DefAESDecrypt(CipherData, Tag)
                print(Green + f'Decrypted Plain Text : {PlainData.decode('utf-8')}' + Reset)
            else:
                PlainData = self.AESDecrypt(CipherData, Tag, MajorKey, MinorKey)
                print(Green + f'Decrypted Plain Text : {PlainData.decode('utf-8')}' + Reset)
        except Exception as e:
            print(Red + f'Error Happened in Encryptor.DecryptText() : {str(e)}' + Reset)
            sys.exit(0)

class PlayGround:
    def __init__(self):
        self.n = None

    def Home(self):
        try:
            print(Cyan + '****************** Silver Cover ******************' + Reset)
            if EncFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'Encrypted File Name : {EncFileName}' + Reset)
                if MajorKey not in [None, 'None', ''] and MinorKey not in [None, 'None', '']:
                    e = Encryptor()
                    e.EncryptFile(EncFileName)
                else:
                    print(Grey + 'Major Key and Minor Key are required for Encryption..' + Reset)
                    sys.exit(0)
            elif DecFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'Decrypted File Name : {DecFileName}' + Reset)
                if MajorKey not in [None, 'None', ''] and MinorKey not in [None, 'None', '']:
                    d = Encryptor()
                    d.DecryptFile(DecFileName)
                else:
                    print(Grey + 'Major Key and Minor Key are required for Decryption..' + Reset)
                    sys.exit(0)
            elif StegFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'Steg File Name : {StegFileName}' + Reset)
                if InjectFileName not in [None, 'None', '']:
                    i = Injector()
                    i.StegFile(StegFileName, InjectFileName)
                else:
                    print(Grey + 'Inject File Name is required for Steg..' + Reset)
                    sys.exit(0)
            elif DeStegFileName not in [None, 'None', '']:
                if Verbose == True:
                    print(Cyan + f'DeSteg File Name : {DeStegFileName}' + Reset)
                i = Injector()
                i.DeStegFile(DeStegFileName)
            elif GenerateMinorKey == True:
                kg = KeyGenerator()
                RandomMinorKey : str = kg.GenerateRandomMinorKey()
                print(Green + f'Generated Minor Key : {RandomMinorKey}' + Reset)
            elif GenerateMajorKey == True:
                kg = KeyGenerator()
                RandomMajorKey : str = kg.GenerateRandomMajorKey()
                print(Green + f'Generated Major Key : {RandomMajorKey}' + Reset)
            elif GenerateMinorKeyList not in [None, 'None', ''] and GenerateMinorKeyList != 0:
                kg = KeyGenerator()
                MinorKeyList : list[str] = kg.GenerateRandomMinorKeyList(GenerateMinorKeyList)
                print(MinorKeyList)
            elif GenerateMajorKeyList not in [None, 'None', ''] and GenerateMinorKeyList != 0:
                kg = KeyGenerator()
                MajorKeyList : list[str] = kg.GenerateRandomMajorKeyList(GenerateMajorKeyList)
                print(MajorKeyList)
            elif EncryptText not in [None, 'None', '']:
                e = Encryptor()
                e.EncryptText(EncryptText)
            elif DecryptText not in [None, 'None', '']:
                e = Encryptor()
                e.DecryptText(DecryptText)
            elif GenerateSplitter not in [None, 'None', ''] and GenerateSplitter != 0:
                kg = KeyGenerator()
                Split : str = kg.GenerateSplitter(GenerateSplitter)
                print(Green + f'Generated Splitter : {Split}' + Reset)
            elif ZeroCount == False and NoneBool == False:
                kg = KeyGenerator()
                SplitterList : list[str] = kg.GenerateRandomSplitterList(GenerateSplitterList, DigitCount)
                print(str(SplitterList))
            elif GenerateRSAKeyList not in [None, 'None', ''] and GenerateRSAKeyList != 0:
                l = Loader()
                kg = KeyGenerator()
                res : tuple = kg.GenerateRandomRSAKeyList(GenerateRSAKeyList)
                d = str(res).encode('utf-8')
                FileName = 'RSAKeyList.txt' if OutputFileName in [None, 'None', ''] else OutputFileName
                l.SaveFile(FileName, d)
        except Exception as e:
            print(Red + f'Error Happened in PlayGround.Home() : {str(e)}' + Reset)
            sys.exit(0)

if __name__ == '__main__':

    Red = Fore.RED + Style.BRIGHT
    Green = Fore.GREEN + Style.BRIGHT
    Cyan = Fore.CYAN + Style.BRIGHT
    Grey = Fore.LIGHTBLACK_EX + Style.BRIGHT
    Black = Fore.BLACK + Style.BRIGHT
    Magenta = Fore.MAGENTA + Style.BRIGHT
    Reset = Fore.RESET + Style.RESET_ALL

    p = ArgumentParser()
    p.add_argument('-v', action='store_true', help='Verbose')
    p.add_argument('-e', type=str, help='File Name To Be Encrypted')
    p.add_argument('-d', type=str, help='File Name To Be Decrypted')
    p.add_argument('-mnk', type=str, help='AES Minor Key') #The Minor Key Will Be Used For The Encryption/Decryption If The User Don't Know What To Write Just Type 'def'
    p.add_argument('-mjk', type=str, help='AES Major Key') #The Major Key Will Be Used For The Encryption/Decryption If The User Don't Know What To Write Just Type 'def'
    p.add_argument('-s', type=str, help='File Name Used For Steg')
    p.add_argument('-f', type=str, help='File Name Injected Into Steg')
    p.add_argument('-ds', type=str, help='File Name Used For DeSteg')
    p.add_argument('-gmnk', action='store_true', help='Generate Random Minor Key') #For The User To Generate Their Own Unique Minor Key Away From The Default Minor Key List ('def')
    p.add_argument('-gmjk', action='store_true', help='Generate Random Major Key') #For The User To Generate Their Own Unique Major Key Away From The Default Major Key List ('def')
    p.add_argument('-gmnkl', type=int, help='Generate Random Minor Key List') #In Case If The User Wanted To Change The Default Minor Key List ('def') With Another One With Their Own Count
    p.add_argument('-gmjkl', type=int, help='Generate Random Major Key List') #In Case If The User Wanted To Change The Default Major Key List ('def') With Another One With Their Own Count
    p.add_argument('-et', type=str, help='Encrypt Plain Text To Cipher Data')
    p.add_argument('-dt', type=str, help='Decrypt Cipher Data File To Plain Text')
    p.add_argument('-o', type=str, help='Output File Name')
    p.add_argument('-splt', type=str, help='Splitter For Steg/DeSteg')
    p.add_argument('-gsplt', type=int, help='Generate Random Splitter For Steg/DeSteg') #For The User To Generate Their Own Unique Minor Key Away From The Default Splitter List ('def')
    p.add_argument('-gspltl', type=int, help='Generate Random Splitter List For Steg/DeSteg') #In Case If The User Wanted To Change The Default Splitter List ('def') With Another One With Their Own Count
    p.add_argument('-dc', type=int, help='Digit Count For Each Splitter In The Splitter List For Steg/DeSteg') #In Case If The User Wanted To Change The Default Splitter List ('def') With Another One With Their Own Count
    p.add_argument('-grsakl', type=int, help='Generate Random RSA Key List') #In Case If The User Wanted To Change The Default RSA Key List ('def') With Another One With Their Own Count
    p.add_argument('-rsak', type=str, help='RSA Key Type rnd/def')
    a = p.parse_args()

    EncFileName = str(a.e)
    DecFileName = str(a.d)
    MinorKey = str(a.mnk)
    MajorKey = str(a.mjk)
    StegFileName = str(a.s)
    InjectFileName = str(a.f)
    DeStegFileName = str(a.ds)
    GenerateMinorKeyList : int = a.gmnkl
    GenerateMajorKeyList : int = a.gmjkl
    EncryptText = str(a.et)
    DecryptText = str(a.dt)
    OutputFileName = str(a.o)
    Splitter : str = a.splt
    Verbose : bool = bool(a.v)
    GenerateMinorKey : bool = bool(a.gmnk)
    GenerateMajorKey : bool = bool(a.gmjk)
    GenerateSplitter : int = a.gsplt
    GenerateSplitterList : int = a.gspltl
    DigitCount : int = a.dc
    GenerateRSAKeyList : int = a.grsakl
    RSAKeyType = str(a.rsak)

    ZeroCount : bool = True if GenerateSplitterList == 0 and DigitCount == 0 else False
    NoneBool : bool = True if GenerateSplitterList in [None, 'None', ''] and DigitCount in [None, 'None', ''] else False

    pg = PlayGround()
    pg.Home()
